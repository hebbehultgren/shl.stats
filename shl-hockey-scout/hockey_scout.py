class SHLhockeyscout:
    def __init__(self, data):
        self.data = data


    def get_players(self,):
        return self.data[0]["stats"]
    

    def find_player(self, player_name):
        for player in self.get_players():
            if player_name == player["info"]["fullName"]:
                return player

        return None


    def show_players(self, ):
        players = []
        for player in self.get_players():
            players.append({
                "name":player["info"]["fullName"],
                "team":player["info"]["team"]["name"],
                "points":player["TP"]
})
        return players




    def show_player(self, player_name):
        player = self.find_player(player_name)
        return player


    def get_player_stats(self, player_name):
        player = self.find_player(player_name)
        stats = {}
        if player is None:
            return None
        stats["name"] = player["info"]["fullName"]
        stats["team"] = player["info"]["team"]["name"]
        stats["games"] = player["GP"]
        stats["plus_minus"] = player["PlusMinus"]
        stats["goals"] = player["G"]
        stats["assists"] = player["A"]
        stats["points"] = player["TP"]
        stats["toi"] = player["TOI_GP"]
        return stats

    def display_player_stats(self, player_name):
        stats =self.get_player_stats(player_name)
        if stats is None:
            return None
        print("===Spelarprofil===")
        print(f"Namn: {stats["name"]}")
        print(f"Lag: {stats["team"]}")
        print(f"Antal matcher: {stats["games"]}")
        print(f"Mål: {stats["goals"]}")
        print(f"Assist: {stats["assists"]}")
        print(f"Poäng: {stats["points"]}")
        print(f"Istid per match: {stats["toi"]}")
        print(f"+-: {stats["plus_minus"]}")