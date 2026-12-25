"""Tests for lesson 8. They use a fake model and a database in memory, so they need no Ollama."""

import sqlite3

import pytest
from course_support.fakes import scripted

from main import SCHEMA, build_messages, extract_code, make_database, run_query, write_sql


def test_build_messages_puts_the_role_and_rules_in_the_system_message():
    system, human = build_messages("a hotel receptionist", ["Be brief.", "Never invent a price."], "Do you have a pool?")
    assert (system.type, system.content) == ("system", "You are a hotel receptionist.\n- Be brief.\n- Never invent a price.")
    assert (human.type, human.content) == ("human", "Do you have a pool?")


@pytest.mark.parametrize(
    "reply",
    [
        "SELECT 1;",
        "```sql\nSELECT 1;\n```",
        "```\nSELECT 1;\n```",
        "Here is the query:\n\n```sql\nSELECT 1;\n```\nIt returns one row.",
        "```sql\nSELECT 1;\n```\nOr:\n```sql\nSELECT 2;\n```",
    ],
)
def test_extract_code_finds_the_code(reply):
    assert extract_code(reply) == "SELECT 1;"


def test_run_query_returns_the_rows():
    sql = "select guest from bookings join rooms on room = number where type = 'sea view'"
    assert run_query(make_database(), sql) == [("Guest B",)]


@pytest.mark.parametrize("sql", ["DELETE FROM bookings", "DROP TABLE rooms", "", "Sorry, I cannot do that.", "selection"])
def test_run_query_refuses_anything_but_a_select(sql):
    connection = make_database()
    with pytest.raises(ValueError, match="Only a SELECT statement is allowed."):
        run_query(connection, sql)
    assert connection.execute("SELECT count(*) FROM bookings").fetchone() == (3,)


def test_the_database_itself_refuses_changes_while_a_query_runs():
    seen = []

    class Spy:
        def __init__(self, connection):
            self.connection = connection

        def execute(self, sql):
            seen.append(self.connection.execute("PRAGMA query_only").fetchone()[0])
            return self.connection.execute(sql)

    connection = make_database()
    run_query(Spy(connection), "SELECT 1")
    assert 1 in seen, "PRAGMA query_only must be ON when the SELECT runs"
    connection.execute("INSERT INTO rooms VALUES (301, 'suite', 220)")


def test_read_only_is_turned_off_again_after_a_failed_query():
    connection = make_database()
    with pytest.raises(sqlite3.Error):
        run_query(connection, "SELECT nothing FROM nowhere")
    connection.execute("INSERT INTO rooms VALUES (301, 'suite', 220)")


def test_write_sql_sends_the_tables_and_returns_only_the_code():
    model = scripted("Sure!\n```sql\nSELECT count(*) FROM bookings;\n```")
    assert write_sql(model, "How many bookings are there?") == "SELECT count(*) FROM bookings;"
    (messages,) = model.calls
    assert [message.type for message in messages] == ["system", "human"]
    assert SCHEMA in messages[1].content and "How many bookings are there?" in messages[1].content
