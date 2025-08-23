from pathlib import Path
import os
from dotenv import load_dotenv

#env
BASE_DIR = Path(__file__).parent.parent.parent
path_to_env = BASE_DIR / ".env"
load_dotenv(path_to_env)

#path
path_to_messages = BASE_DIR / "resources" / "messages"
path_to_images = BASE_DIR / "resources" / "images"
path_to_prompts = BASE_DIR / "resources" / "prompts"
path_to_json = BASE_DIR / "resources" / "json"

#keys
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
TG_BOT_API_KEY = os.environ["TG_BOT_API_KEY"]
