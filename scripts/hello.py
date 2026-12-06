# /// script
# dependencies = [
#   "plumbum",
#   "cyclopts",
# ]
# requires-python = ">=3.14"
# ///

from cyclopts import App
from plumbum.cmd import echo

app = App()


@app.default
def main(name: str = "Eragon", age: int = 20):
    print("Hello World!")
    print(echo["Hello world from plumbum echo"])
    print(f"Hello {name}. You are {age} years old")


if __name__ == "__main__":
    app()
