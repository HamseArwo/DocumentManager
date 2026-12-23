from typing import Protocol
from pathlib import Path
current = Path.cwd() / "database"
print(current)
class StorageBackend():
    def save(self, name:str, content:str) -> None:
        pass
    def get (self,name:str) -> str:
        file = Path(current / f"{name}")
        return(file.read_text(encoding="utf-8"))
    def lists (self) -> list[str]: 
        pass
    def delete (self, name:str) ->  str:
        pass

stb = StorageBackend()
stb.get("hello.txt")
