import typer
from typing import Annotated
from storage import StorageBackend

app = typer.Typer()
stb = StorageBackend()

@app.command()
def add(
    name: str, 
    body: Annotated[str, typer.Option("--content", "-c", help="Added content you want in the file")]
    ):

    print(f"Adding {name} with the body of {body}")


@app.command()
def get(name: str):
    print(stb.get(name), f"<-- was inside {name}")
    print(f"Deleting user: {name}")
@app.command()
def list():
    print("Listing files....")

@app.command()
def delete(hame: str):
    print("Deleting Files...")

if __name__ == "__main__":
    app()
