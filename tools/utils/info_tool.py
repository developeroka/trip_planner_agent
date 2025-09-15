import requests

class InfoTool:
        BASE_URL = "https://wft-geo-db.p.rapidapi.com/v1/geo/cities"

        @staticmethod
        def get_city_facts(city: str):
                qid = InfoTool.get_wikidata_qid(city)

                headers = {
                    "x-rapidapi-key": "a2d5bd8ec6msh2bbdb64aef801f6p181b53jsnad190c346e39",
                    "x-rapidapi-host": "wft-geo-db.p.rapidapi.com"
                }

                response = requests.get(InfoTool.BASE_URL + '/' + qid, headers=headers)

                if response.status_code == 200:
                        data = response.json()["data"]
                        print(data)
                        return {
                                "population": data.get("population"),
                                "country": data.get("country"),
                                "region": data.get("region"),
                        }
                return {"error": f"Could not fetch time for {city}"}

        @staticmethod
        def get_wikidata_qid(city_name: str):
                url = f"https://en.wikipedia.org/w/api.php?action=query&format=json&titles={city_name}&prop=pageprops"
                try:
                        headers = {
                                "User-Agent": "RoshaBot/1.0 (developeroka@gmail.com)"
                                # Wikipedia requests you identify yourself
                        }
                        response = requests.get(url, headers=headers)
                        response.raise_for_status()
                        data = response.json()

                        pages = data.get("query", {}).get("pages", {})
                        for page_id, page_info in pages.items():
                                wikidata_id = page_info.get("pageprops", {}).get("wikibase_item")
                                if wikidata_id:
                                        return wikidata_id
                        return None  # If no wikibase_item found

                except requests.exceptions.RequestException as e:
                        print(f"Request failed: {e}")
                        return None

                except ValueError as e:
                        print(f"Invalid JSON: {e}")
                        return None
