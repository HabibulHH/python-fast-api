import base64
import binascii


def encode_cursor(item_id: int) -> str:
    """Encode a row id into an opaque, URL-safe cursor string."""
    return base64.urlsafe_b64encode(str(item_id).encode()).decode()


def decode_cursor(cursor: str) -> int:
    """Decode an opaque cursor back into a row id.

    Raises ValueError if the cursor is malformed.
    """
    try:
        raw = base64.urlsafe_b64decode(cursor.encode()).decode()
        return int(raw)
    except (binascii.Error, UnicodeDecodeError, ValueError) as exc:
        raise ValueError("invalid cursor") from exc
