from sqlalchemy import MetaData, Table, Column, Integer, String, Insert, create_engine, update, DateTime, func, insert

# Initialize database engine and tracking metadata for SQLite
engine = create_engine("sqlite:///player_scores.db")
metadata_obj = MetaData()

# Define structural relational schema for persistent leaderboard entries

score_history = Table(
    "player_scores",
    metadata_obj,
    Column("id", Integer, primary_key= True),
    Column("Name", String, nullable=False),
    Column("Score", Integer, nullable=False),
    Column("PlayedAt", DateTime, nullable=False, server_default=func.current_timestamp()),
)

# Physically emit schema creation tracking statements to the engine instance
metadata_obj.create_all(engine)


def initialize_leaderboard(player_name, score, leaderboard_name):
    """
    Inserts a fresh player profile record directly into the persistence layer.

    Spins up an explicit transactional connection pool instance context block to 
    safely execute structural SQL insert mapping queries without leakage.

    :param player_name: str representing the primary key name identifier of the competitor
    :param score: int payload value representing the starting initial score metric
    :return: None
    """
    with engine.begin() as conn:
        initial_score = Insert(leaderboard_name).values(Name = player_name, Score = score)

        conn.execute(initial_score)


def update_leaderboard(player_name, score, leaderboard_name):
    """
    Modifies an existing player's score entry based on target identity matches.

    Utilizes core SQL expression builders to conditionally execute transaction 
    updates targeting records matching the specific primary key name constraint.

    :param player_name: str representing the primary key identifier query constraint
    :param score: int value representing the modified target score payload state
    :return: None
    """
    with engine.begin() as conn:

        stmt = (update(leaderboard_name)
        .where(leaderboard_name.c.Name == player_name)
        .values(Score=score))

        conn.execute(stmt)


def record_game_score(player_name, score, leaderboard_name):
    with engine.begin() as conn:
        conn.execute(
            insert(leaderboard_name).values(Name=player_name, Score=score)
        )