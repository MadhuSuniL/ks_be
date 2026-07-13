import json
from typing import Any, Dict, Optional
from uuid import UUID


def is_valid_uuid(uuid_to_test: Any) -> bool:
    try:
        UUID(str(uuid_to_test))
        return True
    except ValueError:
        return False


def safe_json_loads(json_str: Optional[str]) -> Dict[str, Any]:
    if not json_str:
        return {}
    try:
        return json.loads(json_str)
    except json.JSONDecodeError:
        return {}
