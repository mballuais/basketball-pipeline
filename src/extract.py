import requests

def get_team(team_name):
    response = requests.get(f"https://www.thesportsdb.com/api/v1/json/3/searchteams.php?t={team_name}")
    data = response.json()
    return (data["teams"][0])

def get_team_players(team_id):
    response = requests.get(f"https://www.thesportsdb.com/api/v1/json/3/lookup_all_players.php?id={team_id}")
    data = response.json()
    return (data["player"])


if __name__ == "__main__":
    team=get_team("Paris Basketball")
    players=get_team_players(team["idTeam"])
    for item in players:
        print(f"{item["strPlayer"]}-{item["strPosition"]}- {item["strHeight"]}")