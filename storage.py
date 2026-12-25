from typing import Protocol
from pathlib import Path
current = Path.cwd() / "database"
print(current)
class StorageBackend():
    def save(self, name:str, content:str) -> None:
        file = Path(current / f"{name}")
        if not self.file_exists(file):
            file.touch()
            file.write_text(content, encoding="utf-8")
        else:
            print(f"File {name} already exists.")
        
        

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
stb.save("goodbye.txt", "goodbye, world!")
print(stb.get("goodbye.txt"))
