import plotly.express as px
import pandas as pd
from sqlalchemy import create_engine
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "../data/basketball.db")

def load_from_db():
    engine = create_engine(f'sqlite:///{DB_PATH}')
    df = pd.read_sql('players', con=engine)
    return df

def plot_height_by_position(df):
    df_grouped = df.groupby("strPosition")["height_m"].mean().reset_index()
    fig = px.bar(df_grouped, x="strPosition", y="height_m", title="Moyenne des tailles par position")
    fig.show()
    return fig

if __name__ == "__main__":
    df = load_from_db()
    plot_height_by_position(df)