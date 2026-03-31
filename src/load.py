from sqlalchemy import create_engine
from src.extract import get_team, get_team_players
from src.transform import transform_players
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "../data/basketball.db")

def load_players(df):
    engine = create_engine(f'sqlite:///{DB_PATH}')
    df.to_sql('players', con=engine, if_exists='replace')
    print("Data loaded successfully")

if __name__ == "__main__":
    team=get_team("Paris Basketball")
    players=get_team_players(team["idTeam"])
    df = transform_players(players)
    load_players(df)