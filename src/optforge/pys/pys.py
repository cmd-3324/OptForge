import json
import os
from pathlib import Path
from typing import Annotated
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from typer import Exit, Option, Typer, prompt

msg = """
    This simple command line lists all python scripts both recursivly and un-recursively in a nice table.
"""

app = Typer(
    name = "List all python source files in a large complex source code.",
    no_args_is_help = True,
    help = msg
)

cwd = Path().cwd()
cns = Console()

def scan_dir( path: Path = cwd, recursive:bool = True):
    if not path.exists():
        cns.print(Panel(f"Path {path} is invalid.", title="Error", border_style="red"))
        raise Exit(code=1)

    cns.print("[cyan] Scanning Py Files.[/cyan]")
    ignore_folders = {'venv', '.venv'}
    for root, _, files in path.walk():
        _[:] = [dir for dir in _ if dir not in ignore_folders]
        for name in files:
            if name.lower().endswith(".py"):
                yield (root / name).resolve()
        if not recursive:
            break

@app.command("loadpy")
def loadpy():
    ...

@app.command("scan", help="Primary Function to scan and show result.")
def main(
    save_to: Annotated[bool, Option("--save", "-o", help="Save result as json.")] = False,
    recursive: Annotated[bool, Option("--recursive/--no-recursive", "-r", help="Recursive search")] = True
):
    search_path = prompt(r"Search Python files in here or elsewhere ? (e.g. D:\Project\?): ", default=cwd)
    save_to_path = cwd
    if save_to:
        save_to_path = prompt(r"Save Result File in here or elsewhere ? (e.g. I:\staging\ ?)", default=cwd)
        if not os.path.isdir(save_to_path):
            cns.print(Panel(f"Path {save_to_path} is invalid.", title="Error", border_style="red"))
            raise Exit(code=1)

    table = Table(title="Python Files", header_style="bold cyan")
    table.add_column("#", justify="right", style="green")
    table.add_column("Path", style="white")
    res = {}
    for i , f in enumerate(scan_dir(Path(search_path), recursive=recursive), start=1):
        table.add_row(str(i), str(f))
        res[i] = str(f)
    cns.print(Panel(table, title="pys", border_style="cyan"))

    if save_to:
        out_file = Path(save_to_path) / "py_files.json"
        with open(out_file, "w") as f:
            json.dump(res ,f, indent=2)
        cns.print(f"[dark_sea_green1] Json File Saved to {out_file}. [/dark_sea_green1]")
