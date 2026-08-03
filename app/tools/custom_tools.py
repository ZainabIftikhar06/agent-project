import numexpr
from langchain_core.tools import tool

@tool
def calculate_expression(expression: str) -> str:
    """Evaluates a basic mathematical expression safely using numexpr."""
    try:
        allowed_chars = "0123456789+-*/(). "
        if not all(char in allowed_chars for char in expression):
            return "Error: Invalid characters in mathematical expression."
        
        # Safe mathematical evaluation without arbitrary code execution risk
        result = numexpr.evaluate(expression).item()
        return f"Calculation Result: {result}"
    except Exception as e:
        return f"Error executing calculation: {str(e)}"

tools_list = [calculate_expression]