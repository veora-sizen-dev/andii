"""Integration tests for the PostgreSQL RLS reference schema.

Requires a local PostgreSQL with the schema applied and a login role `saas_app`
with password `saas_app` (see run_rls_tests.sh). Tests connect only as the
application role, so they exercise the policies rather than a superuser bypass.
"""

from __future__ import annotations

import os

import psycopg
import pytest

DSN = os.environ.get(
    "RLS_DSN",
    "host=127.0.0.1 port=5432 dbname=saas_rls user=saas_app password=saas_app",
)


def connect():
    return psycopg.connect(DSN, autocommit=False)


@pytest.fixture()
def db():
    with connect() as conn:
        yield conn
        conn.rollback()


def set_context(conn, tenant: str | None, user: str | None) -> None:
    if tenant is None:
        conn.execute("SELECT set_config('app.tenant_id', '', true)")
    else:
        conn.execute("SELECT set_config('app.tenant_id', %s, true)", (tenant,))
    if user is None:
        conn.execute("SELECT set_config('app.user_id', '', true)")
    else:
        conn.execute("SELECT set_config('app.user_id', %s, true)", (user,))


def test_tenant_a_sees_only_tenant_a_orders(db):
    set_context(db, "tenant-a", "user-1")
    rows = db.execute("SELECT tenant_id FROM app.orders ORDER BY created_at").fetchall()
    assert rows == [("tenant-a",), ("tenant-a",)]


def test_tenant_b_sees_only_tenant_b_orders(db):
    set_context(db, "tenant-b", "user-3")
    rows = db.execute("SELECT tenant_id FROM app.orders").fetchall()
    assert rows == [("tenant-b",)]


def test_user_outside_membership_sees_nothing(db):
    set_context(db, "tenant-a", "user-3")
    assert db.execute("SELECT count(*) FROM app.orders").fetchone()[0] == 0
    assert db.execute("SELECT count(*) FROM app.tenants").fetchone()[0] == 0


def test_missing_context_is_deny_by_default(db):
    set_context(db, None, None)
    assert db.execute("SELECT count(*) FROM app.orders").fetchone()[0] == 0
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        db.execute(
            "INSERT INTO app.orders (tenant_id, owner_id, currency, amount_cents) VALUES ('tenant-a','user-1','USD',100)"
        )


def test_insert_with_wrong_tenant_is_rejected(db):
    set_context(db, "tenant-a", "user-1")
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        db.execute(
            "INSERT INTO app.orders (tenant_id, owner_id, currency, amount_cents) VALUES ('tenant-b','user-1','USD',100)"
        )


def test_insert_with_wrong_owner_is_rejected(db):
    set_context(db, "tenant-a", "user-1")
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        db.execute(
            "INSERT INTO app.orders (tenant_id, owner_id, currency, amount_cents) VALUES ('tenant-a','user-3','USD',100)"
        )


def test_insert_for_self_succeeds_and_is_visible(db):
    set_context(db, "tenant-a", "user-1")
    row = db.execute(
        "INSERT INTO app.orders (tenant_id, owner_id, currency, amount_cents) VALUES ('tenant-a','user-1','USD',250) RETURNING id, tenant_id"
    ).fetchone()
    assert row[1] == "tenant-a"
    assert db.execute("SELECT count(*) FROM app.orders WHERE id = %s", (row[0],)).fetchone()[0] == 1


def test_cannot_move_order_to_another_tenant(db):
    set_context(db, "tenant-a", "user-1")
    order_id = db.execute("SELECT id FROM app.orders LIMIT 1").fetchone()[0]
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        db.execute("UPDATE app.orders SET tenant_id = 'tenant-b' WHERE id = %s", (order_id,))


def test_cross_tenant_delete_affects_zero_rows(db):
    set_context(db, "tenant-a", "user-1")
    order_b = db.execute("SELECT id FROM app.orders WHERE tenant_id = 'tenant-b'").fetchone()
    assert order_b is None  # invisible, so the application cannot address it
    set_context(db, "tenant-b", "user-3")
    order_b = db.execute("SELECT id FROM app.orders WHERE tenant_id = 'tenant-b'").fetchone()[0]
    set_context(db, "tenant-a", "user-1")
    db.execute("DELETE FROM app.orders WHERE id = %s", (order_b,))
    assert db.execute("SELECT count(*) FROM app.orders").fetchone()[0] == 2


def test_memberships_are_self_only(db):
    set_context(db, "tenant-a", "user-1")
    rows = db.execute("SELECT user_id FROM app.memberships").fetchall()
    assert rows == [("user-1",)]


def test_index_supports_tenant_owner_created_query(db):
    set_context(db, "tenant-a", "user-1")
    plan = "\n".join(
        row[0]
        for row in db.execute(
            "EXPLAIN SELECT id FROM app.orders WHERE tenant_id = 'tenant-a' AND owner_id = 'user-1' ORDER BY created_at DESC LIMIT 20"
        ).fetchall()
    )
    assert "orders_tenant_owner_created_idx" in plan
