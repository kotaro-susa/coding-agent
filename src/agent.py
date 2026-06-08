from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIResponsesModel

from instructions import INSTRUCTIONS
from mcp_servers import context7, run_python
from tools import register_tools

load_dotenv()

model = OpenAIResponsesModel("gpt-5.4-mini")

agent = Agent(
    model=model,
    instructions=INSTRUCTIONS,
    toolsets=[run_python, context7],
)

register_tools(agent)
