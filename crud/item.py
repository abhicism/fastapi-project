import models


# ----------------------
# CREATE Item (with user)
# ----------------------
def create_item(db, item, user_id):
    db_item = models.Item(
        name=item.name,
        description=item.description,
        owner_id=user_id
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


# ----------------------
# GET all items (optional: can later filter by user)
# ----------------------
def get_items(db):
    return db.query(models.Item).all()


# ----------------------
# GET single item
# ----------------------
def get_item(db, item_id):
    return db.query(models.Item).filter(models.Item.id == item_id).first()


# ----------------------
# UPDATE item
# ----------------------
def update_item(db, item_id, updated_item):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        return None

    item.name = updated_item.name
    item.description = updated_item.description
    db.commit()
    db.refresh(item)
    return item


# ----------------------
# DELETE item
# ----------------------
def delete_item(db, item_id):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        return {"error": "Item not found"}

    db.delete(item)
    db.commit()
    return {"message": "Deleted successfully"}