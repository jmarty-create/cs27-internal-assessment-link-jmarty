import requests

BULLETIN_URL = "https://aws.slf.ch/api/bulletin/caaml/en/json"

# The API organises the ratings not using numbers but actually uses text, I convert the text into numbers using a python dictionary
DANGER_LEVELS = {
    "low": 1,
    "moderate": 2,
    "considerable": 3,
    "high": 4,
    "very_high": 5
}
# these are the regions that have been converted and given names with the regions ids, still only in switzerland
REGION_IDS = {
    "Aigle - Leysin": "CH-1113",
    "Monthey - Val d'Illiez": "CH-1312",
    "Martigny - Verbier": "CH-4115",
    "Haut Val de Bagnes": "CH-4116",
    "Arolla": "CH-4123",
    "Val d'Anniviers": "CH-4124",
    "Saas Fee": "CH-4223",
    "Zermatt": "CH-4222",
    "Gstaad": "CH-1222",
    "Grindelwald": "CH-1242",
    "Engelberg": "CH-2122",
    "Davos": "CH-5123",
    "Flims": "CH-5124",
    "Bernina": "CH-7112"
}

#function that fetches and obtains the data from the server

def get_eaws_danger_level(location):
    region_id = REGION_IDS.get(location) # takes the users inputted location and uses the ID
    if region_id is None:
        return None
    response = requests.get(BULLETIN_URL)
    data = response.json() #converts the json files to dictionaries
    bulletins = data["bulletins"] #accessing values with "bulletins" dictionary key
    for bulletin in bulletins:
        for region in bulletin["regions"]:
            if region["regionID"] == region_id:
                rating = bulletin["dangerRatings"][0]["mainValue"] #mainValue are the ratings, here I take the first one for that region that is most recent
                return DANGER_LEVELS[rating]
