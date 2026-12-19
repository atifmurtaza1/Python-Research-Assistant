
from research_assistant.pdfreader import extract_pdf_text

pdf_path = input("Enter PDF file path: ").strip()

try:
    text = extract_pdf_text(pdf_path)

    print("\nPDF extraction successful!")
    print("\nExtracted content:\n")
    print(text[:2000])

except (ValueError, FileNotFoundError) as error:
    print(f"Error: {error}")
