import typer
from typing import Annotated
from storage import StorageBackend, LocalStorageBackend
from validation import validate_filename, file_exists

app = typer.Typer()
stb : StorageBackend = LocalStorageBackend()

@app.command()
def add(
    name: str, 
    body: Annotated[str, typer.Option("--content", "-c", help="Added content you want in the file")],
    overwrite: Annotated[bool,typer.Option("--overwrite", "-o", help="Overwrite the file if it already exists")] = False
    ):
    if not validate_filename(name):
        return
    print(f"Filename: {name}")
    print(f"Overwrite: {overwrite}")
    print(f"Content: {body}")
    stb.save(name,body, overwrite=overwrite)


@app.command()
def get(name: str):
    if not file_exists(name):
        return
    if not validate_filename(name):
        return
    print(f"Getting content of {name}")
    content = stb.get(name)
    print(content)
@app.command()
def list():
    print("Listing files....")

    print(*stb.lists(), sep=", ")


@app.command()
def delete(name: str):
    if not file_exists(name):
            return
    if not validate_filename(name):
        return
    print("Deleting Files...")
    print(stb.delete(name))

if __name__ == "__main__":
    app()
