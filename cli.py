import typer
from typing import Annotated
from storage import StorageBackend

app = typer.Typer()
stb = StorageBackend()

@app.command()
def add(
    name: str, 
    body: Annotated[str, typer.Option("--content", "-c", help="Added content you want in the file")],
    overwrite: Annotated[bool,typer.Option("--overwrite", "-o", help="Overwrite the file if it already exists")] = False
    ):

    print(f"Filename: {name}")
    print(f"Overwrite: {overwrite}")
    print(f"Content: {body}")
    stb.save(name,body, overwrite=overwrite)


@app.command()
def get(name: str):
    print(f"Getting content of {name}")
    content = stb.get(name)
    print(content)
@app.command()
def list():
    print("Listing files....")
    print(*stb.lists(), sep=", ")


@app.command()
def delete(name: str):
    print("Deleting Files...")
    print(stb.delete(name))

if __name__ == "__main__":
    app()
