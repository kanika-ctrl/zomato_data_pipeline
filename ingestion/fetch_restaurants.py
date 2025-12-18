import requests
def fetch_restaurant():
    url="https://overpass-api.de/api/interpreter"

    query="""
    [out:json];
    area["name"="India"]["boundary"="administrative"]["admin_level"="2"]->.india;
    area["name"="Delhi"]["boundary"="administrative"]["admin_level"="4"]->.delhi;
    area["name"="Haryana"]["boundary"="administrative"]["admin_level"="4"]->.haryana;
    (
    node["amenity"="restaurant"](area.delhi);
    node["amenity"="restaurant"](area.haryana);
    way["amenity"="restaurant"](area.delhi);
    way["amenity"="restaurant"](area.haryana);
    );
    out center;
    """
    response =requests.post(
        url,
        data={"data":query}
    )
    data=response.json()
    print(response.status_code)
    print(type(data))
    return data





