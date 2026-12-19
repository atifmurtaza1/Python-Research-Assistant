
from research_assistant.pdfreader import extract_pdf_text
from research_assistant.qa import ask_pdf_question

pdf_path = input("Enter PDF path: ").strip()

try:
    print("\nReading PDF...")
    pdf_text = extract_pdf_text(pdf_path)

    print("\nPDF is ready. Ask your question!")

    while True:
        question = input("\nYour question (type exit to quit): ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        try:
            answer = ask_pdf_question(pdf_text, question)
            print("\nAnswer:\n")
            print(answer)

        except Exception as error:
            print(f"Error: {error}")

except Exception as error:
    print(f"Error: {error}")
