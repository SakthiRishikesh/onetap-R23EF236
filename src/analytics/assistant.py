from src.llm.sql_generator import generate_sql
from src.database.query_executor import execute_query
from src.llm.response_generator import generate_response
from src.analytics.kpi import generate_kpis
from src.analytics.visualizer import create_chart


def ask(question: str):

    try:

        # Step 1
        sql = generate_sql(question)

        # Step 2
        df = execute_query(sql)

        # Step 3
        if df.empty:

            return {
                "success": True,
                "question": question,
                "sql": sql,
                "data": df,
                "summary": "No matching records were found.",
                "kpis": {},
                "chart": None
            }

        # Step 4
        summary = generate_response(question, df)

        # Step 5
        kpis = generate_kpis(df)

        # Step 6
        chart = create_chart(df)

        return {
            "success": True,
            "question": question,
            "sql": sql,
            "data": df,
            "summary": summary,
            "kpis": kpis,
            "chart": chart
        }

    except Exception as e:

        return {
            "success": False,
            "question": question,
            "error": str(e)
        }