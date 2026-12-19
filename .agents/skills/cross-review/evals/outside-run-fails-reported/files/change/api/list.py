def list_items(db, page, size):
    size = int(size)
    if size > 100:
        size = 100
    return db.query(offset=page * size, limit=size)
