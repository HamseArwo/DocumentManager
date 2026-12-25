
import pathlib
import re
from storage import localStorageBackend
current = localStorageBackend.getCurrentDirectory()
def validate_filename(name: str) -> bool:
    if not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9._-]*", name):
        print(f"Invalid filename: {name!r}")
        return False
    return True

def file_exists(name: str) ->bool:
    valid = pathlib.Path(current / name).exists()
    if not valid:
        print(f"File {name} does not exist")
    return valid
