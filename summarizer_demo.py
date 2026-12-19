
from research_assistant.pdfreader import extract_pdf_text
from research_assistant.summarizer import summarize_text

pdf_path = input("Enter PDF path: ").strip()

try:
    print("\nExtracting PDF text...")
    extracted_text = extract_pdf_text(pdf_path)

    print("Generating summary...")
    summary = summarize_text(extracted_text)

    print("\n========== PDF SUMMARY ==========\n")
    print(summary)

except Exception as error:
    print(f"\nError: {error}")
