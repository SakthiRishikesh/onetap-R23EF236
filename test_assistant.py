from src.analytics.assistant import ask

question = input("Ask a question: ")

result = ask(question)

if result["success"]:

    print("\nGenerated SQL:\n")
    print(result["sql"])

    print("\nData:\n")
    print(result["data"])

    print("\nSummary:\n")
    print(result["summary"])

    print("\nKPIs:\n")
    print(result["kpis"])

else:

    print(result["error"])