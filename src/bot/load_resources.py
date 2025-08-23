from src.settings.config import path_to_messages, path_to_images, path_to_prompts, path_to_json
import json


def load_messages(name: str) -> str:
    with open(path_to_messages / f"{name}.txt", encoding="utf-8") as file:
        return file.read()

def load_prompt(name: str) -> str:
    with open(path_to_prompts / f"{name}.txt", encoding="utf-8") as file:
        return file.read()

def load_image(name: str) -> str:
    return str(path_to_images / f"{name}.jpg")

def load_menu(name: str) -> dict:
    with open(path_to_json / f"{name}.json", encoding="utf-8") as file:
        content = file.read()
        return json.loads(content)


