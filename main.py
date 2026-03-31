from src.extract import get_team, get_team_players
from src.transform import transform_players
from src.load import load_players

def run_pipeline(team_name):
    team = get_team(team_name)
    players = get_team_players(team["idTeam"])
    df = transform_players(players)
    load_players(df)


if __name__ == "__main__":
    run_pipeline("Paris Basketball")