from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .utils.time_tool import TimeTool
from .utils.weather_tool import WeatherTool
from .utils.info_tool import InfoTool
from .plan_agent import plan_my_city_visit

@api_view(["GET"])
def get_time(request, city):
    city_map = {
        "rome": "Europe/Rome",
        "newyork": "America/New_York",
        "tokyo": "Asia/Tokyo",
    }
    tz = city_map.get(city.lower())
    if not tz:
        return Response({"error": "City not supported"}, status=400)

    data = TimeTool.get_city_time(tz)
    return Response(data)

@api_view(["GET"])
def get_weather(request, city):
    data = WeatherTool.get_city_weather(city)
    return Response(data)

@api_view(["GET"])
def get_city_facts(request, city):
    data = InfoTool.get_city_facts(city)
    return Response(data)

@api_view(["GET"])
def plan_city(request, city):
    result = plan_my_city_visit(city)
    return Response(result)