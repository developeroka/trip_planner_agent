from langchain.tools import tool
from .utils.weather_tool import WeatherTool
from .utils.time_tool import TimeTool
from .utils.info_tool import InfoTool

@tool("WeatherTool", return_direct=True)
def weather_tool(city: str) -> str:
    """Get the current weather of a city"""
    return str(WeatherTool.get_city_weather(city))

@tool("TimeTool", return_direct=True)
def time_tool(city: str) -> str:
    """Get the current local time of a city"""
    return str(TimeTool.get_city_time(city))

@tool("CityFactsTool", return_direct=True)
def city_facts_tool(city: str) -> str:
    """Get basic facts about a city"""
    return str(InfoTool.get_city_facts(city))
