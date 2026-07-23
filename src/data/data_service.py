import os
import json
import random
from datetime import date, timedelta


class DataService:
    def __init__(self):
        self.env = {
            "RESOURCES_DIR": os.getenv("RESOURCES_DIR"),
        }

    def data_json(self):
        res_dir = self.env["RESOURCES_DIR"]
        filepath = res_dir if res_dir.endswith("data.jsons") else os.path.join(res_dir, "data.jsons")
        with open(filepath, "r", encoding="utf-8") as jsonFile:
            json_data = json.load(jsonFile)
        return json_data

    def get_ramdom_name(self, json_data, gender):
        key_map = ("namesM", "namesF")[gender == "M"]
        name = (json_data[key_map][random.randint(0, len(json_data[key_map]) - 1)]).capitalize()
        return name

    def get_ramdom_last_name(self, json_data):
        last_name = (json_data["lastNames"][random.randint(0, len(json_data["lastNames"]) - 1)]).capitalize()
        return last_name

    def get_birth_date(self, is_valid):
        date_start = date(1990, 1, 1)
        date_end = date(2005, 12, 31)

        if not is_valid:
            date_start = date(2018, 1, 1)
            date_end = date(2023, 12, 31)

        randay = random.randrange((date_end - date_start).days)
        birth_date = date_start + timedelta(days=randay)
        return birth_date

    def get_email_by_name(self, name, last_name, second_last_name):
        email = self.normalize((name[0:2] + last_name[0:2] + second_last_name +
                                "@yopmail.com").lower())
        return email

    def normalize(self, letter):
        replacements = (
            ("á", "a"),
            ("é", "e"),
            ("í", "i"),
            ("ó", "o"),
            ("ú", "u"),
            ("ñ", "n"),
        )
        for a, b in replacements:
            letter = letter.replace(a, b).replace(a.upper(), b.upper())
        return letter

    def data_user(self):
        print("Se obtiene los datos del usuario 🥸")
        gender = ['M', 'F']
        genero = random.choices(gender)
        json_data = self.data_json()
        name = self.get_ramdom_name(json_data, genero)
        last_name = self.get_ramdom_last_name(json_data)
        second_last_name = self.get_ramdom_last_name(json_data)
        birth_date = self.get_birth_date(True)
        correo = self.get_email_by_name(name, last_name, second_last_name)
        return name, last_name, second_last_name, birth_date, correo

    def get_password(self, name, last_name, second_last_name, birth_date: date):
        return (name[0:2] + last_name[0:2] + second_last_name + "" + str(birth_date.year) + ".").capitalize()