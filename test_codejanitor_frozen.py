
import sqlite3
import pytest


@pytest.fixture
def lookup(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    connection = sqlite3.connect(":memory:")
    connection.executescript("""
        CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT);
        INSERT INTO users VALUES (7, 'Amber'), (12, 'River');
    """)
    calls = []

    class Cursor(sqlite3.Cursor):
        def execute(self, sql, parameters=()):
            calls.append((sql, parameters))
            return super().execute(sql, parameters)

    class Database:
        def cursor(self):
            return connection.cursor(factory=Cursor)

        def close(self):
            pass

    monkeypatch.setattr(sqlite3, "connect", lambda *a, **kw: Database())
    from testing_new import get_user_details as subject

    def invoke(key):
        calls.clear()
        capsys.readouterr()
        answers = iter([key])
        monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
        value = subject()
        assert next(answers, None) is None, "Expected one user input"
        output = capsys.readouterr().out.strip()
        assert len(calls) == 1, "Expected one database lookup"
        return (repr(value) if value is not None else output), calls[0]

    yield invoke
    connection.close()


def test_known_record(lookup):
    assert lookup("7")[0] == repr((7, "Amber"))
    assert lookup("12")[0] == repr((12, "River"))


def test_missing_record(lookup):
    assert lookup("82")[0] == "None"


def test_parameter_binding(lookup):
    _, (first, args) = lookup("7")
    _, (second, other) = lookup("12")
    def values(params):
        return list(map(str, params.values() if isinstance(params, dict) else params))
    assert first == second and values(args) == ["7"] and values(other) == ["12"], "CJ_BINDING_REQUIRED"
