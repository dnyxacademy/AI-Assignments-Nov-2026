
import asyncio
import csv
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient


SERVER_PATH = (
    r"C:\Users\amirtha\AI-Assignments-Nov-2026"
    r"\week-4-agents-and-mcp\03-write-mcp-server\server.py"
)

OUTPUT_FILE = Path(__file__).with_name(
    "agent_evaluation_results.csv"
)


# 10 evaluation test cases
TEST_CASES = [
    {
        "question": "What is irrigation?",
        "expected": True,
        "keyword": "supplying water"
    },
    {
        "question": "Explain drip irrigation.",
        "expected": True,
        "keyword": "plant roots"
    },
    {
        "question": "Explain sprinkler irrigation.",
        "expected": True,
        "keyword": "sprinklers"
    },
    {
        "question": "Where does drip irrigation deliver water?",
        "expected": True,
        "keyword": "plant roots"
    },
    {
        "question": "How does sprinkler irrigation distribute water?",
        "expected": True,
        "keyword": "sprinklers"
    },
    {
        "question": "What factors affect irrigation method selection?",
        "expected": True,
        "keyword": "water availability"
    },
    {
        "question": "How can powdery mildew on rose leaves be treated?",
        "expected": False,
        "keyword": ""
    },
    {
        "question": "Which insecticide controls aphids?",
        "expected": False,
        "keyword": ""
    },
    {
        "question": "What fertilizer should farmers use for maize?",
        "expected": False,
        "keyword": ""
    },
    {
        "question": "When should wheat be harvested?",
        "expected": False,
        "keyword": ""
    }
]


async def main():

    print("Connecting to Agriculture MCP Server...")

    client = MultiServerMCPClient({
        "agri-advisor": {
            "transport": "stdio",
            "command": r"C:\python314\python.exe",
            "args": [SERVER_PATH],
        }
    })

    tools = await client.get_tools()

    lookup_tool = next(
        tool for tool in tools
        if tool.name == "lookup_guidance"
    )

    print("MCP connection successful!")
    print("\nStarting 10 evaluation tests...\n")

    results = []

    for number, test in enumerate(TEST_CASES, start=1):

        question = test["question"]
        retrieved = ""
        found_document = False

        try:
            response = await lookup_tool.ainvoke({
                "query": question,
                "top_k": 5
            })

            if isinstance(response, list):
                retrieved = "\n".join(
                    item.get("text", "")
                    for item in response
                    if isinstance(item, dict)
                )
            else:
                retrieved = str(response)

            retrieved = retrieved.replace("\ufeff", "")
            retrieved = retrieved.replace("ï»¿", "")

            found_document = "[Source:" in retrieved

            if test["expected"]:
                passed = (
                    found_document
                    and test["keyword"].lower()
                    in retrieved.lower()
                )
            else:
                passed = not found_document

            status = "PASS" if passed else "FAIL"

        except Exception as error:
            retrieved = str(error)
            status = "ERROR"

        results.append({
            "Test Case": number,
            "Question": question,
            "Expected Document": test["expected"],
            "Retrieved Document": found_document,
            "Result": status,
            "Retrieved Information": retrieved
        })

        print(f"Test {number}: {status}")
        print(f"Question: {question}")
        print("-" * 45)

    # Save results to CSV
    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    passed = sum(
        1 for item in results
        if item["Result"] == "PASS"
    )

    failed = sum(
        1 for item in results
        if item["Result"] == "FAIL"
    )

    errors = sum(
        1 for item in results
        if item["Result"] == "ERROR"
    )

    print("\n========== EVALUATION SUMMARY ==========")
    print("Total test cases:", len(results))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Errors:", errors)
    print(
        "Pass rate:",
        f"{passed / len(results) * 100:.2f}%"
    )

    print("\nResults saved to:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    asyncio.run(main())
