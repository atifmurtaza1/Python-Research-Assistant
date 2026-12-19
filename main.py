
from pathlib import Path
from urllib.parse import urlparse

from research_assistant.webpage import (
    download_webpage,
    extract_webpage_text
)
from research_assistant.websearch import search_web
from research_assistant.pdfreader import extract_pdf_text
from research_assistant.summarizer import summarize_text
from research_assistant.qa import ask_pdf_question


# Project directories
BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def save_result(filename, content):
    """Save output inside the results folder."""
    try:
        output_file = RESULTS_DIR / filename
        output_file.write_text(content, encoding="utf-8")
        print(f"\nSaved successfully: {output_file}")
    except OSError as error:
        print(f"\nUnable to save file: {error}")


def is_valid_url(url):
    """Check whether a URL uses HTTP or HTTPS and has a valid hostname."""
    try:
        parsed = urlparse(url)

        return (
            parsed.scheme in ("http", "https")
            and bool(parsed.hostname)
            and "." in parsed.hostname
            and " " not in url
        )
    except ValueError:
        return False


# --------------------------------
# WEBPAGE DOWNLOAD
# --------------------------------

def webpage_menu():
    url = input("\nEnter webpage URL: ").strip()

    if not url:
        print("\nError: URL cannot be empty.")
        return

    if not is_valid_url(url):
        print(
            "\nError: Invalid URL. "
            "Enter a valid HTTP or HTTPS URL."
        )
        return

    try:
        print("\nDownloading webpage...")

        html_file = download_webpage(url)
        webpage_text = extract_webpage_text(str(html_file))

        if not webpage_text.strip():
            print("\nWarning: No readable text found on this webpage.")
            return

        save_result(f"{html_file.stem}.txt", webpage_text)

        print("\nWebpage downloaded and text extracted successfully!")

    except Exception as error:
        print(f"\nUnable to download webpage: {error}")


# --------------------------------
# WEB SEARCH
# --------------------------------

def search_menu():
    query = input("\nEnter search query: ").strip()

    if not query:
        print("\nError: Search query cannot be empty.")
        return

    if len(query) < 3:
        print("\nError: Search query must contain at least 3 characters.")
        return

    try:
        print("\nSearching the web...")

        results = search_web(query)

        if not results:
            print("\nNo search results found.")
            return

        output = []
        valid_count = 0

        for result in results:
            url = result.get("href", "")

            if not is_valid_url(url):
                continue

            valid_count += 1

            item = (
                f"Result {valid_count}\n"
                f"Title: {result.get('title') or 'No title'}\n"
                f"URL: {url}\n"
                f"Description: {result.get('body') or 'No description'}\n"
            )

            print("\n" + item)
            output.append(item)

        if not output:
            print("\nNo valid search results found.")
            return

        save_result("search_results.txt", "\n".join(output))

    except Exception as error:
        print(f"\nSearch failed: {error}")


# --------------------------------
# PDF OPERATIONS
# --------------------------------

def pdf_menu():
    pdf_path = input("\nEnter PDF path: ").strip()

    if not pdf_path:
        print("\nError: PDF path cannot be empty.")
        return

    try:
        print("\nLoading PDF...")

        pdf_text = extract_pdf_text(pdf_path)

        if not pdf_text.strip():
            print("\nWarning: No readable text found in this PDF.")
            return

        print("\nPDF loaded successfully!")

    except FileNotFoundError:
        print("\nError: PDF file not found. Check the file path.")
        return

    except ValueError as error:
        print(f"\nInvalid PDF: {error}")
        return

    except Exception as error:
        print(f"\nUnable to load PDF: {error}")
        return

    while True:
        print("\n--- PDF OPTIONS ---")
        print("1. Extract full text")
        print("2. Summarize PDF")
        print("3. Ask a question")
        print("4. Back to main menu")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            print("\n--- EXTRACTED PDF TEXT ---\n")
            print(pdf_text)
            save_result("pdf_extracted_text.txt", pdf_text)

        elif choice == "2":
            try:
                print("\nGenerating summary...")

                summary = summarize_text(pdf_text)

                print("\n--- PDF SUMMARY ---\n")
                print(summary)

                save_result("pdf_summary.txt", summary)

            except Exception as error:
                print(f"\nUnable to summarize PDF: {error}")

        elif choice == "3":
            question = input("\nEnter your question: ").strip()

            if not question:
                print("\nError: Question cannot be empty.")
                continue

            try:
                print("\nGenerating answer...")

                answer = ask_pdf_question(pdf_text, question)

                print("\n--- ANSWER ---\n")
                print(answer)

                save_result("pdf_answer.txt", answer)

            except Exception as error:
                print(f"\nUnable to answer question: {error}")

        elif choice == "4":
            print("\nReturning to main menu...")
            break

        else:
            print("\nInvalid option. Please choose between 1 and 4.")


# --------------------------------
# MAIN APPLICATION
# --------------------------------

def main():
    while True:
        print("\n================================")
        print("     PYTHON RESEARCH ASSISTANT")
        print("================================")
        print("1. Download webpage")
        print("2. Search the web")
        print("3. Work with PDF")
        print("4. Exit")

        choice = input("\nSelect an option: ").strip()

        try:
            if choice == "1":
                webpage_menu()

            elif choice == "2":
                search_menu()

            elif choice == "3":
                pdf_menu()

            elif choice == "4":
                print("\nThank you for using Research Assistant!")
                break

            else:
                print("\nInvalid option. Please select 1, 2, 3, or 4.")

        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")

        except Exception as error:
            print(f"\nUnexpected error: {error}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication closed by user.")
