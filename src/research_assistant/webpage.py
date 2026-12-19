
from pathlib import Path
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup


MAX_DOWNLOAD_SIZE = 5 * 1024 * 1024  # 5 MB

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
    )
}


def validate_url(url: str) -> str:
    """Validate URL format before downloading."""

    if not url or not url.strip():
        raise ValueError("URL cannot be empty.")

    url = url.strip()

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            raise ValueError(
                "Only HTTP and HTTPS URLs are supported."
            )

        if not parsed.hostname:
            raise ValueError("Website hostname is missing.")

        if " " in url:
            raise ValueError("Spaces are not allowed in URLs.")

        if "." not in parsed.hostname:
            raise ValueError("Please enter a valid domain name.")

        try:
            parsed.port
        except ValueError:
            raise ValueError("Invalid port number in URL.")

        return url

    except ValueError:
        raise
    except Exception as error:
        raise ValueError(f"Invalid URL: {error}") from error


def download_webpage(
    url: str,
    output_dir="downloads",
    timeout=15
) -> Path:
    """Download an HTML webpage safely."""

    url = validate_url(url)

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    try:
        with requests.get(
            url,
            headers=HEADERS,
            timeout=timeout,
            stream=True,
            allow_redirects=True
        ) as response:

            response.raise_for_status()

            # Check final URL after redirects
            validate_url(response.url)

            content_type = response.headers.get(
                "Content-Type", ""
            ).lower()

            if "text/html" not in content_type:
                raise ValueError(
                    "The provided URL does not point to an HTML webpage."
                )

            content_length = response.headers.get("Content-Length")

            if content_length:
                try:
                    if int(content_length) > MAX_DOWNLOAD_SIZE:
                        raise ValueError(
                            "Webpage exceeds the 5 MB download limit."
                        )
                except ValueError as error:
                    if "download limit" in str(error):
                        raise
                    raise ValueError(
                        "Invalid Content-Length received from server."
                    )

            # Generate filename from website URL
            parsed_url = urlparse(response.url)

            filename = (
                parsed_url.netloc.replace(":", "_")
                + parsed_url.path.replace("/", "-")
            )

            if not filename or filename.endswith("-"):
                filename = parsed_url.netloc.replace(":", "_") + "-index"

            filename = filename.strip("-") + ".html"

            file_path = output_path / filename
            temp_path = output_path / (filename + ".tmp")

            downloaded_size = 0

            try:
                with temp_path.open("wb") as file:
                    for chunk in response.iter_content(
                        chunk_size=8192
                    ):
                        if not chunk:
                            continue

                        downloaded_size += len(chunk)

                        if downloaded_size > MAX_DOWNLOAD_SIZE:
                            raise ValueError(
                                "Webpage exceeds the 5 MB download limit."
                            )

                        file.write(chunk)

                temp_path.replace(file_path)

            except Exception:
                temp_path.unlink(missing_ok=True)
                raise

            return file_path

    except requests.exceptions.Timeout:
        raise RuntimeError(
            "Website request timed out. Try again later."
        )

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Unable to connect to the website. "
            "Check the URL or your internet connection."
        )

    except requests.exceptions.HTTPError as error:
        status_code = (
            error.response.status_code
            if error.response is not None
            else "Unknown"
        )

        if status_code == 404:
            raise RuntimeError(
                "Page not found (404). Check the webpage URL."
            )

        if status_code == 403:
            raise RuntimeError(
                "Access denied (403). This website blocks the request."
            )

        if status_code == 500:
            raise RuntimeError(
                "Website server error (500). Try again later."
            )

        raise RuntimeError(
            f"HTTP error {status_code}: {error}"
        )

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Webpage download failed: {error}"
        ) from error


def extract_webpage_text(html_file: str) -> str:
    """Extract readable text from downloaded HTML."""

    file_path = Path(html_file)

    if not file_path.exists():
        raise FileNotFoundError(
            f"HTML file not found: {file_path}"
        )

    if file_path.suffix.lower() not in (".html", ".htm"):
        raise ValueError(
            "The provided file is not an HTML file."
        )

    try:
        html_content = file_path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        soup = BeautifulSoup(html_content, "html.parser")

        # Remove unnecessary webpage elements
        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "noscript"
        ]):
            element.decompose()

        webpage_text = soup.get_text(
            separator="\n",
            strip=True
        )

        return webpage_text

    except OSError as error:
        raise RuntimeError(
            f"Unable to read HTML file: {error}"
        ) from error
