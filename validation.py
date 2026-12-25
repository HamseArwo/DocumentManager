
import pathlib
from storage import localStorageBackend
current = localStorageBackend.getCurrentDirectory()
def validate_filename(name: str) -> bool:
    if not name:
        print("Filename is empty")
        return False
    if "/" in name or "\\" or ".." in name:
        print("Filename contains invalid characters")
        return False
    return True

def file_exists(name: str) ->bool:
    valid = pathlib.Path(current / name).exists()
    if not valid:
        print(f"File {name} does not exist")
    return valid
