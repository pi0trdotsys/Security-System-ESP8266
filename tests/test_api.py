"""Testy API czujników (Security_System_API/app.py) z atrapą połączenia MySQL, bez bazy i bez sieci."""

import pymysql
import pytest

import app as api

# ścieżka -> tabela
RESOURCES = {
    "gas": "gas_values",
    "motion": "motion_values",
    "reedswitch": "reedswitch_values",
    "sound": "sound_values",
    "water": "water_values",
}


class FakeCursor:
    def __init__(self, conn):
        self.conn = conn

    def execute(self, sql, params=None):
        self.conn.executed.append((" ".join(sql.split()), params))

    def fetchall(self):
        return self.conn.rows


class FakeConnection:
    def __init__(self, rows=()):
        self.rows = list(rows)
        self.executed = []
        self.commits = 0

    def cursor(self):
        return FakeCursor(self)

    def commit(self):
        self.commits += 1


@pytest.fixture
def db(monkeypatch):
    conn = FakeConnection()
    monkeypatch.setattr(api, "db_connection", lambda: conn)
    return conn


@pytest.fixture
def client():
    api.app.config["TESTING"] = True
    return api.app.test_client()


# ── lista i tworzenie ───────────────────────────────────────────────────────
@pytest.mark.parametrize("name, table", RESOURCES.items())
def test_get_collection_returns_rows_as_json(client, db, name, table):
    db.rows = [{"id": 1, "value": 10, "extra": "ignored"}, {"id": 2, "value": 20}]
    response = client.get(f"/{name}")
    assert response.status_code == 200
    assert response.get_json() == [{"id": 1, "value": 10}, {"id": 2, "value": 20}]
    assert db.executed == [(f"SELECT * FROM {table}", None)]


@pytest.mark.parametrize("name, table", RESOURCES.items())
def test_get_empty_collection_returns_empty_list(client, db, name, table):
    response = client.get(f"/{name}")
    assert response.status_code == 200 and response.get_json() == []


@pytest.mark.parametrize("name, table", RESOURCES.items())
def test_post_inserts_value_and_commits(client, db, name, table):
    response = client.post(f"/{name}", data={"value": "42"})
    assert response.status_code == 201
    assert response.get_data(as_text=True) == "Value created successfully"
    sql, params = db.executed[0]
    assert sql == f"INSERT INTO {table} (value) VALUES (%s)"
    assert params == "42"
    assert db.commits == 1


def test_post_without_value_is_a_bad_request(client, db):
    response = client.post("/gas", data={})
    assert response.status_code == 400
    assert db.commits == 0


def test_collection_rejects_put_and_delete(client, db):
    assert client.put("/gas", data={"value": "1"}).status_code == 405
    assert client.delete("/gas").status_code == 405


# ── pojedynczy odczyt ───────────────────────────────────────────────────────
@pytest.mark.parametrize("name, table", RESOURCES.items())
def test_get_single_value(client, db, name, table):
    db.rows = [{"id": 7, "value": 99}]
    response = client.get(f"/spec{name}/7")
    assert response.status_code == 200
    assert response.get_json() == {"id": 7, "value": 99}
    assert db.executed == [(f"SELECT * FROM {table} WHERE id=%s", (7,))]


@pytest.mark.parametrize("name, table", RESOURCES.items())
def test_get_missing_value_is_404(client, db, name, table):
    response = client.get(f"/spec{name}/123")
    assert response.status_code == 404
    assert response.get_data(as_text=True) == "Something wrong"


@pytest.mark.parametrize("name, table", RESOURCES.items())
def test_put_updates_value(client, db, name, table):
    response = client.put(f"/spec{name}/3", data={"value": "55"})
    assert response.status_code == 201
    assert response.get_json() == {"id": 3, "value": "55"}
    assert db.executed == [(f"UPDATE {table} SET value=%s WHERE id=%s", ("55", 3))]
    assert db.commits == 1


@pytest.mark.parametrize("name, table", RESOURCES.items())
def test_delete_removes_value(client, db, name, table):
    response = client.delete(f"/spec{name}/9")
    assert response.status_code == 200
    assert response.get_data(as_text=True) == "The value with id: 9 has been deleted."
    assert db.executed == [(f"DELETE FROM {table} WHERE id=%s", (9,))]
    assert db.commits == 1


def test_non_numeric_id_is_not_routed(client, db):
    assert client.get("/specgas/abc").status_code == 404
    assert db.executed == []


def test_put_without_value_is_a_bad_request(client, db):
    assert client.put("/specwater/1", data={}).status_code == 400
    assert db.commits == 0


def test_unknown_route_is_404(client, db):
    assert client.get("/temperature").status_code == 404


# ── połączenie z bazą ───────────────────────────────────────────────────────
def test_db_connection_returns_none_when_mysql_is_unreachable(monkeypatch, capsys):
    def refuse(*args, **kwargs):
        raise pymysql.Error("cannot connect")

    monkeypatch.setattr(pymysql, "connect", refuse)
    assert api.db_connection() is None
    assert "cannot connect" in capsys.readouterr().out


def test_db_connection_passes_dict_cursor(monkeypatch):
    seen = {}
    monkeypatch.setattr(pymysql, "connect", lambda **kwargs: seen.update(kwargs) or "conn")
    assert api.db_connection() == "conn"
    assert seen["cursorclass"] is pymysql.cursors.DictCursor
