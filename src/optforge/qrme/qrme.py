import shutil as sh
import subprocess as sb
import tempfile
from pathlib import Path
from sys import platform
from time import sleep

from qrcode import make
from rich.console import Console
from typer import Context, Exit, Typer, prompt

console = Console()
app = Typer(name="QRCODE Generator", help="This script generates and saves a QR code for you.")


def get_unique_path(file_path: Path, count=1) -> Path:
    if not file_path.exists():
        return file_path
        
    while True:
        # Stem returns name of a file in a path without its suffix
        new_path = file_path.with_stem(f"{file_path.stem}_{count}")
        if not new_path.exists():
            return new_path
        count += 1
        
default_dir = Path.home() / "Documents"


@app.callback(invoke_without_command=True)
def _default(ctx: Context) -> None:
    if ctx.invoked_subcommand is None:
        startup()


@app.command("deleteAll")
def _remove_all_qrcodes(base_dir: Path = default_dir):
    if not base_dir.is_dir():
        raise FileNotFoundError(f"{base_dir} does not exist!.")
    files = list(base_dir.glob("qrcode*.png"))
    confirm = prompt("Are you sure to do this ? (Y/N):", default="N")
    try:
        if confirm.upper() == "Y":
           console.print("All PNG files will be gone in 10s - Press [yellow] CTRL + C [/yellow] to STOP")
           sleep(10)
           with tempfile.TemporaryDirectory() as tmp:
               for f in files:
                   sh.move(f,tmp)
           console.print("[red] All The png files created by QRME are gone.[/red]")
    except KeyboardInterrupt:
        console.print("[green] Operation Canceled.[/green]")
# get from - to number - move Or remove them
@app.command()
def startup():
    value: str = prompt("Enter the URL or text", default="")
    if not value.strip():
        console.print("[bold red]Error:[/bold red] Please enter a valid value.")
        raise Exit(code=1)

    
    save_input: str = prompt("Where should I save the file?", default=str(default_dir))
    save_path = Path(save_input).expanduser()

    if save_path.is_dir():
        save_path = save_path / "qrcode.png"
    elif not save_path.suffix:
        save_path = save_path.with_suffix(".png")

    save_path = get_unique_path(save_path)
    save_path.parent.mkdir(parents=True, exist_ok=True)
    shortcuts = {
       'win32' : f"start {save_path}",
       'linux' : f"xdg-open '{save_path}'",
       'darwin' : f"open '{save_path}'", # I use both Linux and Windows 10(Dual boot) but have never used a mac before
    }
    cmd = shortcuts.get(platform)
    result = make(value)
    result.save(save_path)
    console.print("[cyan]Opening QRCODE[/cyan]")
    sleep(3)
    if cmd:
        sb.run(cmd, check=False, shell=True)
    console.print(f"[bold green]Success![/bold green] QR code saved to: [cyan]{save_path}[/cyan]")


if __name__ == "__main__":
    app()
