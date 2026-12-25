from typing import Protocol
from pathlib import Path
current = Path.cwd() / "database"
class StorageBackend():
    def save(self, name:str, content:str, overwrite: bool = False) -> None:
        file = Path(current / f"{name}")

        if overwrite:
            file.write_text(content, encoding="utf-8")
        else:
            file.open("a", encoding="utf-8").write(content)


        pass
    def get (self,name:str) -> str:
        if not self.file_exists(Path(current / f"{name}")):
            return f"File {name} does not exist!"
        file = Path(current / f"{name}")
        return(file.read_text(encoding="utf-8"))
    def lists (self) -> list[str]: 
        pass
    def delete (self, name:str) ->  str:
        pass

    def file_exists(self, file: Path) -> bool:
        return file.exists()

stb = StorageBackend()

