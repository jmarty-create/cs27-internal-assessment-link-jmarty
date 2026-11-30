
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
    # Western Alps
    "Aigle - Leysin": "CH-1113",
    "Monthey - Val d'Illiez": "CH-1312",
    "Martigny - Verbier": "CH-4115",
    "Haut Val de Bagnes": "CH-4116",
    "Arolla": "CH-4123",
    "Val d'Anniviers": "CH-4124",
    "Saas Fee": "CH-4223",
    "Zermatt": "CH-4222",

    # Bernese Alps
    "Gstaad": "CH-1222",
    "Grindelwald": "CH-1242",

    # Central Alps
    "Engelberg": "CH-2122",

    # Eastern Alps and Graubünden
    "Davos": "CH-5123",
    "Flims": "CH-5124",
    "Bernina": "CH-7112"
}

#function that fetches and obtains the data from the server
def get_eaws_danger_level(location):
        return None
