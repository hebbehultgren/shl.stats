import requests
from shl_api import SHLApi
from hockey_scout import SHLhockeyscout

shl_api = SHLApi()
data = shl_api.get_data()

hockey_scout = SHLhockeyscout(data)
player_stats = hockey_scout.get_player_stats("Viktor Lodin")
print(player_stats)
