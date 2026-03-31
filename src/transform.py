import pandas as pd 
from src.extract import get_team, get_team_players

def transform_players(players):
    df = pd.DataFrame(players)
    df["height_m"] = df["strHeight"].str.extract(r"(\d+\.\d+)")
    df["height_m"] = df["height_m"].astype(float)

    df = df[["strPlayer", "strPosition", "height_m"]]
    return df

if __name__ == "__main__":
    team=get_team("Paris Basketball")
    players=get_team_players(team["idTeam"])
    df = transform_players(players)
    print(df)
    print(df.groupby("strPosition")["height_m"].mean())
    