from decouple import config
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent
from .agent_tools import weather_tool, time_tool, city_facts_tool
from langchain.callbacks.base import BaseCallbackHandler

class FunctionCallLogger(BaseCallbackHandler):
    def __init__(self):
        self.calls = []

    def on_tool_start(self, serialized, input_str, **kwargs):
        self.calls.append({
            "tool": serialized.get("name"),
            "parameters": {"city": input_str}
        })

    def get_calls(self):
        return self.calls

def plan_my_city_visit(city: str):
    callback_logger = FunctionCallLogger()
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        api_key=config("OPENAI_API_KEY"),
    )

    tools = [weather_tool, time_tool, city_facts_tool]

    agent = initialize_agent(
        tools,
        llm,
        agent="zero-shot-react-description",
        verbose=True  # shows "thinking" process
    )

    prompt = (
        f"Plan a visit to {city}. "
        "Return a summary with city facts, current weather, and local time. "
        "Also explain what you are doing (thinking)."
    )
    response_text = agent.run(prompt)

    return {
        "thinking":f"To help you plan your visit to {city}, I'll first get some facts, then fetch the current weather and time.",
        "funuction_calls": callback_logger.get_calls(),
        "response": response_text,
    }