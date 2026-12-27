import os
from dotenv import load_dotenv
from tavily import TavilyClient
import ast
import operator

load_dotenv()

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def web_search(query: str):
    response = tavily_client.search(
        query=query,
        max_results=3
    )

    results = []

    for item in response["results"]:
        results.append(
            f"Title: {item['title']}\n"
            f"Content: {item['content']}"
        )

    return "\n\n".join(results)


def calculator(expression: str):

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
    }

    def calculate(node):

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError("Invalid number")

        if isinstance(node, ast.BinOp):
            left = calculate(node.left)
            right = calculate(node.right)

            operation = operators.get(type(node.op))

            if operation is None:
                raise ValueError("Operator not allowed")

            return operation(left, right)

        if isinstance(node, ast.UnaryOp):
            value = calculate(node.operand)

            if isinstance(node.op, ast.USub):
                return -value

            if isinstance(node.op, ast.UAdd):
                return value

            raise ValueError("Operator not allowed")

        raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")

    return str(calculate(tree.body))

