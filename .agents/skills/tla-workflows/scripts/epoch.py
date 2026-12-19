"""Record cooperative worker handoffs. Only the SQLite result is an atomic effect."""
import argparse
import json
import sqlite3
import sys
import uuid
from contextlib import closing
from pathlib import Path


class Denied(Exception):
    pass


def need(ok, reason):
    if not ok:
        raise Denied(reason)


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("db", type=Path, help="one coordinator-owned SQLite file per task")
    parser.add_argument("task")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "status", "revoke", "close"):
        commands.add_parser(name)
    grant = commands.add_parser("grant", help="record a new authorized scope or regrant")
    grant.add_argument("action")
    grant.add_argument("target")
    commands.add_parser("issue").add_argument("worker")
    for name in ("check", "submit"):
        command = commands.add_parser(name)
        command.add_argument("worker")
        command.add_argument("order")
        command.add_argument("epoch", type=int)
        command.add_argument("action")
        command.add_argument("target")
        if name == "submit":
            command.add_argument("result", help="non-sensitive result reference or digest")
    args = parser.parse_args()
    if any(isinstance(x, str) and not x.strip() for x in vars(args).values()):
        parser.error("labels and result references must be nonempty")
    return args


def handle(db, a):
    cmd = a.command
    if cmd == "init":
        db.execute("""CREATE TABLE authority (
            task TEXT PRIMARY KEY, state TEXT, epoch INTEGER, action TEXT, target TEXT)""")
        db.execute("""CREATE TABLE orders (
            id TEXT PRIMARY KEY, worker TEXT, epoch INTEGER, action TEXT, target TEXT,
            result TEXT)""")
        db.execute("INSERT INTO authority VALUES (?, 'inactive', 0, NULL, NULL)", (a.task,))
    auth = db.execute("SELECT * FROM authority WHERE task=?", (a.task,)).fetchone()
    need(auth, "wrong_task")
    if cmd == "status":
        orders = db.execute("SELECT * FROM orders ORDER BY rowid")
        return {"authority": dict(auth), "orders": [dict(o) for o in orders]}
    if cmd == "init":
        return dict(auth)
    need(auth["state"] != "closed", "closed")
    if cmd == "grant":
        db.execute("""UPDATE authority SET state='active', epoch=epoch+1,
                      action=?, target=?""", (a.action, a.target))
    elif cmd in ("revoke", "close"):
        if cmd == "revoke":
            need(auth["state"] == "active", "no_active_grant")
        db.execute("UPDATE authority SET state=?, action=NULL, target=NULL",
                   ("revoked" if cmd == "revoke" else "closed",))
    else:
        need(auth["state"] == "active", auth["state"])
        if cmd == "issue":
            order_id = uuid.uuid4().hex
            need(not db.execute("SELECT 1 FROM orders WHERE worker=? AND epoch=? AND result IS NULL",
                                (a.worker, auth["epoch"])).fetchone(), "already_issued")
            db.execute("INSERT INTO orders VALUES (?,?,?,?,?,NULL)",
                       (order_id, a.worker, auth["epoch"], auth["action"], auth["target"]))
        else:
            order_id = a.order
            order = db.execute("SELECT * FROM orders WHERE id=?", (order_id,)).fetchone()
            need(order, "unknown_order")
            need(order["worker"] == a.worker, "wrong_worker")
            need(order["epoch"] == a.epoch == auth["epoch"], "stale_epoch")
            need(order["action"] == a.action == auth["action"], "wrong_action")
            need(order["target"] == a.target == auth["target"], "wrong_target")
            need(order["result"] is None, "already_submitted")
            if cmd == "submit":
                db.execute("UPDATE orders SET result=? WHERE id=?", (a.result, order_id))
        row = db.execute("SELECT * FROM orders WHERE id=?", (order_id,)).fetchone()
        return {"task": a.task, "order": dict(row)}
    return dict(db.execute("SELECT * FROM authority").fetchone())


def main():
    a = arguments()
    read_only = a.command in ("check", "status")
    try:
        if a.command == "init":
            with a.db.open("xb"):
                pass
        uri = a.db.resolve().as_uri() + ("?mode=ro" if read_only else "?mode=rw")
        with closing(sqlite3.connect(uri, uri=True, isolation_level=None)) as db:
            db.row_factory = sqlite3.Row
            db.execute("BEGIN" if read_only else "BEGIN IMMEDIATE")
            result = handle(db, a)
            db.commit()
    except Denied as exc:
        print(json.dumps({"status": "denied", "reason": str(exc)}))
        return 1
    except (sqlite3.Error, OSError, ValueError) as exc:
        print(json.dumps({"status": "error", "reason": str(exc)}))
        return 2
    print(json.dumps({"status": "ok", "command": a.command, **result}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
