import json

FILE_NAME = "expenses.json"


# ---------------- LOAD DATA ----------------
def load_data():

    try:

        with open(FILE_NAME, "r") as file:

            return json.load(file)

    except FileNotFoundError:

        return []


# ---------------- SAVE DATA ----------------
def save_data(data):

    with open(FILE_NAME, "w") as file:

        json.dump(data, file, indent=4)