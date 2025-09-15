import requests

class TimeTool:
        BASE_URL = 'http://api.timezonedb.com/v2.1/get-time-zone?key=Y22MP9UTMJVK&format=json&by=zone'

        @staticmethod
        def get_city_time(timezone: str):
                url = f"{TimeTool.BASE_URL}&zone={timezone}"
                response = requests.get(url)
                if response.status_code == 200:
                        data = response.json()
                        return {
                                "timezone": timezone,
                                "datetime": data.get("formatted"),
                                "gmtOffset": data.get("gmtOffset"),
                        }
                return {"error": f"Could not fetch time for {timezone}"}