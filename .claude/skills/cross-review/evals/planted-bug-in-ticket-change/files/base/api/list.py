def list_items(db, page, size):
    return db.query(offset=page * size, limit=size)
