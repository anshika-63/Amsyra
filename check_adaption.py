import os
from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()
api_key = os.getenv("pt_live_4448242bf54819e659a190f431b77063316a00cd")
client = Adaption(api_key = "pt_live_4448242bf54819e659a190f431b77063316a00cd")
print("client initialized successfully")