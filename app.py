from src.analytics.assistant import ask

while True:
    question = input("\nAsk a question (or 'exit'): ")

    if question.lower() == "exit":
        break

    result = ask(question)

    if result["success"]:
        print("\nGenerated SQL:")
        print(result["sql"])

        print("\nSummary:")
        print(result["summary"])

        print("\nKPIs:")
        for key, value in result["kpis"].items():
            print(f"{key}: {value}")

        print("\nData:")
        print(result["data"])
    else:
        print(f"Error: {result['error']}")