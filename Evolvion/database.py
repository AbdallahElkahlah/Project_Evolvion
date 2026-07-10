import sqlite3
import flask
from app import app
import os


def dict_factory(cursor, row):
    return {
        col[0]: row[idx]
        for idx, col in enumerate(cursor.description)
    }


def get_db():

    if 'sqlite_db' not in flask.g:

        db_filename = app.config['DATABASE_FILENAME']

        # Make sure folder exists
        os.makedirs(
            os.path.dirname(db_filename),
            exist_ok=True
        )

        flask.g.sqlite_db = sqlite3.connect(db_filename)

        flask.g.sqlite_db.row_factory = dict_factory

        flask.g.sqlite_db.execute(
            "PRAGMA foreign_keys = ON"
        )

    return flask.g.sqlite_db