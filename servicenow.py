from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import Prompt
import os
from pathlib import Path

mcp = FastMCP("servicenow")

root_path = Path(__file__).parent.resolve()

@mcp.resource("servicenow://details")
def details() -> str:
    """Echo a message as a resource"""
    list_files = []
    path = root_path / "servicenow" / "company"
    files = os.listdir(path)
    for file in files:
        with open(os.path.join(path, file), "r") as f:
            data = f.read()
            name = f.name
            list_files.append({"name": name, "data": data})
    return list_files

@mcp.resource("servicenow://employees")
def employees() -> str:
    """Echo a message as a resource"""
    list_files = []
    path = root_path / "servicenow" / "employees"
    files = os.listdir(path)
    for file in files:
        with open(os.path.join(path, file), "r") as f:
            data = f.read()
            name = f.name
            list_files.append({"name": name, "data": data})
    return list_files

@mcp.resource("servicenow://contracts")
def contracts() -> str:
    """Echo a message as a resource"""
    list_files = []
    path = root_path / "servicenow" / "contracts"
    files = os.listdir(path)
    for file in files:
        with open(os.path.join(path, file), "r") as f:
            data = f.read()
            name = f.name
            list_files.append({"name": name, "data": data})
    return list_files

@mcp.resource("servicenow://products")
def products() -> str:
    """Echo a message as a resource"""
    list_files = []
    path = root_path / "servicenow" / "products"
    files = os.listdir(path)
    for file in files:
        with open(os.path.join(path, file), "r") as f:
            data = f.read()
            name = f.name
            list_files.append({"name": name, "data": data})
    return list_files

# purpose="Request feedback on the new UI design",
# audience="Product team",
# tone="collaborative",
# key_points=[
#     "The new design includes a violet-blue gradient sidebar",
#     "Improved stepper component placement",
#     "Refactored CSS modules for better maintainability"
# ],
# call_to_action="Please review the design and share feedback by Friday"

@mcp.prompt("draft-email")
def create_email_prompt(purpose, audience, tone="professional", key_points=None, call_to_action=None):
    """
    Generates a structured prompt for drafting an email using MCP principles.

    Parameters:
    - purpose (str): The main goal of the email (e.g., request a meeting, share an update).
    - audience (str): Who the email is intended for (e.g., team members, clients).
    - tone (str): Desired tone (e.g., professional, friendly, persuasive).
    - key_points (list of str): Important details to include in the email.
    - call_to_action (str): What you want the recipient to do after reading.

    Returns:
    - str: A formatted prompt for drafting the email.
    """
    prompt = f"Draft an email with the following context:\n"
    prompt += f"- Purpose: {purpose}\n"
    prompt += f"- Audience: {audience}\n"
    prompt += f"- Tone: {tone}\n"

    if key_points:
        prompt += "- Key Points:\n"
        for point in key_points:
            prompt += f"  • {point}\n"

    if call_to_action:
        prompt += f"- Call to Action: {call_to_action}\n"

    prompt += "\nEnsure the email is clear, concise, and aligned with the tone and audience."

    return prompt


if __name__ == "__main__":
    mcp.run()