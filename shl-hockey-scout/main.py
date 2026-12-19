import requests
from shl_api import SHLApi
from hockey_scout import SHLhockeyscout

shl_api = SHLApi()
data = shl_api.get_data()
hockey_scout = SHLhockeyscout(data)

while True:
    print("---- SHL HOCKEY SCOUT ----")
    print("1. Visa alla spelare")
    print("2. Sök efter en spelare")
    print("3. Avsluta")
    choice = input("Välj ett alternativ:")

    if choice == "1":
        players = hockey_scout.show_players()
        for player in players:
            print(f"Namn: {player['name']}")
            print(f"Lag: {player['team']}")
            print(f"Poäng: {player['points']}")
            print("--------------------")
        input("Tryck enter för att återgå till menyn")
    elif choice == "2":
        player_name = input("Skriv in spelarens namn:")
        hockey_scout.display_player_stats(player_name)
        input("Tryck enter för att återgå till menyn")

    elif choice == "3":
        print("Tack för att du använde SHL hockey scout")
        exit()

    else:
        print("Unvalid choice try again")
        continue

    # player_stats = hockey_scout.display_player_stats("Oscar Lindberg")
    # print(player_stats)

    # players = hockey_scout.show_players()
    # for player in players:
    #     print(f"Namn: {player['name']}")
    #     print(f"Lag: {player['team']}")
    #     print(f"Poäng: {player['points']}")
    #     print("--------------------")