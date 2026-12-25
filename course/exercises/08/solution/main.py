"""Lesson 8: roles, and generating code.

Run it with Ollama running: `python main.py "How many bookings does each room have?"`.
"""

import os
import re
import sqlite3
import sys

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"
SCHEMA = """CREATE TABLE rooms (number INTEGER PRIMARY KEY, type TEXT, price INTEGER);
CREATE TABLE bookings (id INTEGER PRIMARY KEY, room INTEGER REFERENCES rooms(number), guest TEXT, nights INTEGER);"""
DATA = """INSERT INTO rooms VALUES (101, 'garden', 90), (102, 'garden', 95), (201, 'sea view', 140);
INSERT INTO bookings VALUES (1, 101, 'Guest A', 3), (2, 201, 'Guest B', 2), (3, 101, 'Guest C', 1);"""


def make_model() -> BaseChatModel:
    return ChatOllama(model=MODEL_NAME, temperature=0, num_predict=300)


def make_database() -> sqlite3.Connection:
    """Return a small practice database that lives in memory and disappears when the program ends."""
    connection = sqlite3.connect(":memory:")
    connection.executescript(SCHEMA + DATA)
    return connection


def build_messages(role: str, rules: list[str], request: str) -> list[BaseMessage]:
    """Return a system message with the role and the rules, then a human message with the request.

    The system message is "You are <role>." on the first line, then each rule on its own line after "- ".
    """
    system = "\n".join([f"You are {role}.", *(f"- {rule}" for rule in rules)])
    return [SystemMessage(system), HumanMessage(request)]


def extract_code(reply: str) -> str:
    """Return the code inside the first ``` block of a reply, or the whole reply when there is no block.

    The word after the opening marks, such as sql, is not part of the code. Spaces around the code are removed.
    """
    block = re.search(r"```[ \t]*\w*[ \t]*\n(.*?)```", reply, re.DOTALL)
    return (block.group(1) if block else reply).strip()


def run_query(connection: sqlite3.Connection, sql: str) -> list[tuple]:
    """Run one SELECT statement and return its rows, with the database set to read-only.

    Anything that does not start with SELECT raises `ValueError("Only a SELECT statement is allowed.")`.
    `PRAGMA query_only = ON` makes SQLite itself refuse every change. It is turned off again afterwards.
    """
    if not re.match(r"select\b", sql.strip(), re.IGNORECASE):
        raise ValueError("Only a SELECT statement is allowed.")
    connection.execute("PRAGMA query_only = ON")
    try:
        return connection.execute(sql).fetchall()
    finally:
        connection.execute("PRAGMA query_only = OFF")


def write_sql(model: BaseChatModel, question: str) -> str:
    """Ask the model for a query that answers `question`, and return only the SQL."""
    rules = ["Write one SELECT statement for SQLite.", "Use only the tables below.", "Reply with the SQL only."]
    messages = build_messages("a careful database analyst", rules, f"{SCHEMA}\n\nQuestion: {question}")
    return extract_code(model.invoke(messages).text)


def main() -> None:
    question = " ".join(sys.argv[1:]) or "Which guests are staying in a sea view room?"
    sql = write_sql(make_model(), question)
    print(f"{question}\n\n{sql}\n")
    try:
        print(run_query(make_database(), sql))
    except (ValueError, sqlite3.Error) as error:
        print(f"The query was not usable: {error}")


if __name__ == "__main__":
    main()
