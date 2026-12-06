import random
import secrets
import string as st
from sys import platform
from typing import Annotated

import pyperclip as pyp
from plyer import notification
from rich.console import Console
from rich.text import Text
from rich.theme import Theme
from typer import Argument, Exit, Option, Typer, echo, run

app = Typer(
    name="RanPass",
    no_args_is_help=True,
    help="Get your password in a sec!; Run 'ranpass --help' for more."
)
# We relized that GC gets ride of any objec in python if there is not ref for it.
custom_theme = Theme({
    "ok": "bold green",
    "warn": "yellow",
    "err": "bold red",
    "dim": "grey50"
})
console = Console(theme=custom_theme)
@app.command("--help")

@app.command("help")
def show_help():
    console.print()

    title = Text("RANPASS", style="bold bright_cyan")
    title.append("  |  Password Generator", style="bold white")

    console.print(
        Panel(
            "[bold white]Generate secure passwords in seconds![/bold white]\n"
            "[dim]Simple • Fast • Customizable • Clipboard Ready[/dim]",
            title=title,
            border_style="bright_cyan",
            padding=(1, 3),
        )
    )

    
    table = Table(
        title="COMMAND OPTIONS",
        box=box.ROUNDED,
        border_style="bright_blue",
        header_style="bold bright_cyan",
        show_lines=True
    )

    table.add_column("Option", style="bold green")
    table.add_column("Short", style="yellow")
    table.add_column("Description", style="white")

    table.add_row("--letter", "-l", "Include lowercase letters")
    table.add_row("--number", "-n", "Include numbers")
    table.add_row("--stuff", "-s", "Include special characters")
    table.add_row("--min", "", "Set minimum password length (default: 8)")
    table.add_row("--max", "", "Set maximum password length (default: 16)")

    console.print(table)

    
    examples = Table(
        title="EXAMPLES",
        box=box.SIMPLE,
        show_header=False,
        padding=(0, 2)
    )

    examples.add_column("Command", style="bold green")
    examples.add_column("Description", style="white")

    examples.add_row("ranpass 12", "Generate a 12-character password")
    examples.add_row("ranpass 16 -l", "Include lowercase letters")
    examples.add_row("ranpass 12 -n", "Include numbers")
    examples.add_row("ranpass 16 -s", "Include special characters")
    examples.add_row("ranpass 12 -l -n -s", "Include all selected character types")

    console.print(examples)

    console.print(
        Panel(
            "[bold green]Your password is automatically copied to your clipboard![/bold green]\n"
            "[dim]Use --help for command-specific information.[/dim]",
            border_style="green",
            padding=(1, 2)
        )
    )

    console.print("[dim]RanPass • Made with Python[/dim]", justify="center")

def _swap_end(passw: str) -> str:
    first, rest, last = passw[0], passw[1:-1], passw[-1]
    rest = "*" * (len(passw) - 2)
    res = first + rest + last
    return res


@app.command()
def ranpass(
    length: Annotated[int | None, Argument(help="Length of the password")] = None,
    letter: Annotated[bool, Option("--letter", "-l", help="Include letters")] = False,
    number: Annotated[bool, Option("--number", "-n", help="Include numbers")] = False,
    signs: Annotated[bool, Option("--stuff", "-s", help="Include Signse.g. #@%!*/\\")] = False,
    min_len: Annotated[int, Option("--min", help="Minimum password length")] = 5,
    max_len: Annotated[int, Option("--max", help="Maximum password length")] = 20,
):
    if min_len > max_len:
        console.print("[bold red]Error:[/bold red] --min cannot be greater than --max.", style="err")
        raise Exit(code=1)
        
    if length is not None and (length < min_len or length > max_len):
        console.print(f"[bold red]Length must be between {min_len} and {max_len}.[/bold red]")
        raise Exit(code=1)
    chars = ""
    if length is None:
        length = random.randint(min_len, max_len)
    if letter:
        chars += st.ascii_lowercase
    if number:
        chars += st.digits
    if signs:
        chars += st.punctuation
    if not chars:
        chars = st.ascii_letters + st.digits + st.punctuation

    password = "".join(secrets.choice(chars) for _ in range(length))
    echo(_swap_end(password))
    shortcut = {
        'win32': "win + v",
        "linux": "ctrl + shift + v",
        "darwin": "command + v",
    }
    cmd = shortcut.get(platform, "ctrl + v")
    pyp.copy(password)
    notification.notify(title="Password Copied!", message=_swap_end(password), app_name="Python", timeout=4)

    console.print(f"Copied Password to Clipboard. Paste with {cmd}.", style="ok")


def main() -> None:
    run(ranpass)


if __name__ == "__main__":
    main()