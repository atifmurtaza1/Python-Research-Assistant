
from research_assistant.websearch import search_web


results = search_web("Python programming language", 5)

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Title:", result.get("title"))
    print("URL:", result.get("href"))
    print("Description:", result.get("body"))
