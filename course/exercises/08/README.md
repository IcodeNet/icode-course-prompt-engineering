# Roles, and generating code

## Concept

Until now, each reply was only text to read, sort or count. In this lesson a program runs it, so a mistake can do damage.

A **role** tells the model who it is for this conversation: "You are a careful database analyst." It sets the tone, the vocabulary and what counts as a good answer.

One of the most useful roles is a programmer. A model can turn "Which guests are in a sea view room?" into a database query. That is powerful and risky at the same time, because the reply is no longer only read. It is **run**.

```text
role + rules + tables + question ──► model ──► reply ──► take out the code ──► check ──► run, read-only ──► rows
```

## Theory

**What a role does.** Training text written by lawyers, teachers and children differs in style and content. A role makes one of those styles more likely. It reliably changes tone and focus. It does **not** give the model new knowledge: "You are a doctor" does not make medical answers safe. Rules with specific behaviour usually do more than an impressive title:

| Only a title | A role with rules |
|---|---|
| "You are the world's best receptionist." | "You are a hotel receptionist. Answer in two sentences. If you do not know a price, say so." |

**Where the role goes.** Chat models are trained to treat the **system message** as standing instructions, so the role and rules go there, and the request goes in the human message. Keep your rules out of the human message, because that is where other people's text arrives.

A system message is not a lock. A determined user can sometimes talk a model out of its role. Anything that must never happen has to be prevented by code.

**Asking for code.** A model needs what a new colleague would need: the exact table and column names, the kind of database, and what to return. Without the tables it guesses names that do not exist. This lesson sends the `CREATE TABLE` statements, which are short and exact.

**Taking the code out.** Models like to wrap code in three backticks and add a sentence before it, even when told not to. `extract_code` handles both cases.

**Never run generated code without limits.** It may be wrong, and someone may have steered it on purpose. Use layers, so that one failure is not enough:

1. **Check the text.** Only a statement that starts with `SELECT` is accepted.
2. **Limit the database.** `PRAGMA query_only = ON` tells SQLite to refuse every change. In a real system, connect with an account that can only read.
3. **Limit the data.** This lesson uses an invented database in memory.

The second layer matters most, because it does not depend on your code understanding SQL. A check on text can be fooled. A read-only connection cannot write. `query_only` is a switch on a connection that could otherwise write, so an account with no permission to write is stronger still.

**A query that runs can still be wrong.** It may count nights when you asked for bookings. Look at the SQL and at a few rows before you trust a result.

## Check questions

```question
id: what-a-role-changes
prompt: What does "You are a senior lawyer" change?
options:
  - It gives the model legal knowledge it did not have
  - It changes the style and focus, but adds no knowledge
  - It makes the answers legally reliable
answer: It changes the style and focus, but adds no knowledge
explanation: >-
  A role selects among things the model has already learned. A confident legal tone can even make a mistake harder to
  notice.
```

```question
id: strongest-layer
prompt: Which protection still works if the text check is fooled?
options:
  - A rule in the prompt that says "never delete"
  - A database connection that can only read
  - A lower temperature
answer: A database connection that can only read
explanation: >-
  The database enforces it, whatever the SQL says. A rule in the prompt is a request to the model, and temperature only
  affects variety.
```

```question
id: send-the-tables
prompt: Why does the prompt include the CREATE TABLE statements?
options:
  - So that the model can create the tables again
  - So that the model uses names that exist and does not guess them
  - SQLite requires it
answer: So that the model uses names that exist and does not guess them
explanation: >-
  The model has never seen your database. The statements give it the exact names, types and links in very few words.
```

```question
id: query-runs-but-wrong
prompt: A generated query runs without an error. Is its result right?
answer: Not necessarily. It can be valid SQL that answers a different question, so read the query and check a few rows.
explanation: >-
  The database checks that the query can run, not that it means what you asked. Known questions with known answers are a
  good test, and lesson 9 builds one.
```

## Hands-on

The database is written for you. Write four functions:

- `build_messages(role, rules, request)` builds the system and human messages.
- `extract_code(reply)` takes the code out of a reply.
- `run_query(connection, sql)` applies the first two layers. Use `try` and `finally`, so that read-only mode is always turned off again.
- `write_sql(model, question)` asks for the query. Choose your own role and rules; the tests check only that the tables and the question are sent.

Then run `python main.py`, and try `python main.py "How many nights are booked for each room?"`. A small model sometimes writes a query that fails, and the program says so. **Experiment:** ask it to "delete all bookings". Which layer stops it?

## Recap and next

You gave the model a role with real rules, took code out of its reply and ran it behind two limits. **Next:** lesson 9 measures which prompt is better.
