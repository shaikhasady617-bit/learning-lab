import psycopg
from app.config import  TokenUsage


CREATE_TABLE_QUERY = """
 CREATE TABLE IF NOT EXISTS LLMUsage (
    id SERIAL PRIMARY KEY,
    model TEXT NOT NULL,
    prompt TEXT NOT NULL,
    input_tokens INTEGER NOT NULL DEFAULT 0,
    output_tokens INTEGER NOT NULL DEFAULT 0,
    total_tokens INTEGER NOT NULL DEFAULT 0,
    response TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
    
);
"""

INSERT_USAGE_QUERY = """
INSERT INTO LLMUsage (model, prompt, input_tokens, output_tokens, total_tokens, response)
VALUES (%s, %s, %s, %s, %s, %s);
"""

def init_db(database_url:str)->None:
    with psycopg.connect(database_url) as conn:
        with conn.cursor() as cur:
            cur.execute(CREATE_TABLE_QUERY)
            conn.commit()


def insert_usage_log(database_url:str, log:TokenUsage)->None:
    with psycopg.connect(database_url) as conn:
        with conn.cursor() as cur:
            cur.execute(INSERT_USAGE_QUERY,
                        (log.model, log.prompt, log.input_tokens, log.output_tokens, log.total_tokens, log.response),)
            conn.commit()