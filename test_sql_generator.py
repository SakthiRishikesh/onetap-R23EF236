from src.llm.sql_generator import generate_sql
from src.database.query_executor import execute_query
from src.llm.response_generator import generate_response

question = input("Ask a question: ")

sql = generate_sql(question)

print("\nGenerated SQL:\n")
print(sql)

result = execute_query(sql)

print("\nSQL Result:\n")
print(result)

answer = generate_response(question, result)

print("\nAI Explanation:\n")
print(answer)