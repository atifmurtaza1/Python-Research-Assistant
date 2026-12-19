# Python Research Assistant

A Python-based research assistant that helps users search the web, download webpages, extract information from PDF documents, generate AI-powered summaries, and ask questions about PDF content.

The project uses **Ollama with Qwen 2.5 3B** to provide local AI functionality without requiring a paid API key.

## Features

- **Webpage Download:** Download HTML webpages from URLs.
- **Webpage Text Extraction:** Extract readable text from downloaded webpages.
- **Web Search:** Search the internet using DuckDuckGo.
- **PDF Text Extraction:** Extract text from PDF documents.
- **AI PDF Summarization:** Generate summaries using a locally running AI model.
- **PDF Question Answering:** Ask questions about PDF content and receive AI-generated answers.
- **Result Saving:** Save extracted text, search results, summaries, and answers.
- **Automated Testing:** Test project functionality using pytest.

## Technologies Used

- Python
- Ollama
- Qwen 2.5 3B
- PyMuPDF
- Requests
- BeautifulSoup4
- DuckDuckGo Search (DDGS)
- Pytest

## Requirements

- Python 3.10 or later
- Ollama installed
- Qwen 2.5 3B model
- Internet connection for web search and webpage downloading

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/atifmurtaza1/Atif-Portfolio-Site.git
```

Alternatively, download this project repository and navigate to its directory.

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the virtual environment**

Linux/macOS:

```bash
source venv/bin/activate
```

**4. Install project dependencies**

```bash
python -m pip install -e .
```

**5. Install Ollama and download the AI model**

Install Ollama from:

https://ollama.com/

Download the model:

```bash
ollama pull qwen2.5:3b
```

## Run the Application

Start the application using:

```bash
python main.py
```

The application provides an interactive menu:

1. Download webpage
2. Search the web
3. Work with PDF
4. Exit

## Run Automated Tests

Run the complete test suite:

```bash
python -m pytest -v
```

The project currently includes **22 automated tests** covering its main modules.

## Project Structure

```text
Ai Python Project/
│
├── main.py
├── pyproject.toml
├── requirements.txt
│
├── src/
│   └── research_assistant/
│       ├── __init__.py
│       ├── webpage.py
│       ├── websearch.py
│       ├── pdfreader.py
│       ├── summarizer.py
│       └── qa.py
│
├── tests/
│   ├── test_webpage.py
│   ├── test_websearch.py
│   ├── test_pdfreader.py
│   ├── test_summarizer.py
│   └── test_qa.py
│
├── downloads/
├── results/
└── venv/
```

## AI Model

This project uses **Qwen 2.5 3B** through Ollama.

The model runs locally on the user's computer, allowing PDF summarization and question answering without an OpenAI API key.

## Future Improvements

- Add a graphical user interface.
- Improve PDF handling for scanned documents.
- Add support for additional document formats.
- Improve AI response accuracy and context handling.
- Add more automated tests.

## Author

**Atif Murtaza**

Python / Django Backend Developer

GitHub: https://github.com/atifmurtaza1

