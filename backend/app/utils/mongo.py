from typing import Optional
from bson import ObjectId


def to_object_id(id_str: str) -> Optional[ObjectId]:
    if not id_str:
        return None
    try:
        return ObjectId(id_str)
    except Exception:
        return None
