from typing import Protocol
from pathlib import Path
current = Path.cwd() / "database"
current.mkdir(parents=True, exist_ok=True)
class StorageBackend(Protocol):
    def save(self, name:str, content:str, overwrite: bool = False) -> None:
        pass
    def get (self,name:str) -> str:
        pass
    def lists (self) -> list[str]:
        pass
    def delete (self, name:str) ->  str:
        pass

class localStorageBackend(StorageBackend):
    def save(self, name:str, content:str, overwrite: bool = False) -> None:
        file = Path(current / f"{name}")

        if overwrite:
            file.write_text(content, encoding="utf-8")
        else:
            file.open("a", encoding="utf-8").write(content)

    def get (self,name:str) -> str:
        file = Path(current / f"{name}")
        return(file.read_text(encoding="utf-8"))

    def lists (self) -> list[str]:
        return [f.name for f in current.iterdir() if f.is_file()]

    def delete (self, name:str) ->  str:
        file = Path(current / f"{name}")
        file.unlink()
        return f"File {name} deleted successfully"

    @classmethod
    def getCurrentDirectory(self) -> Path:
           return current

