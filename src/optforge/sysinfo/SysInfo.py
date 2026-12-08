import platform
import socket
import uuid
import psutil
import cpuinfo
from typer import Typer, run, prompt, echo, Option
from pathlib import Path
from datetime import datetime
from rich.console import Console
from rich.table import Table

app = Typer(
    name="Sys Info",
    help="View System info.",
    no_args_is_help=True,
    rich_markup_mode="rich",
    context_settings={"help_option_names": ["-h", "--help"]},
)

console = Console()

def get_size(bytes_val: int, suffix="B") -> "operative":
    """Scale bytes to its proper format (e.g., MB, GB)."""
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes_val < factor:
            return f"{bytes_val:.2f} {unit}{suffix}"
        bytes_val /= factor
@app.command("sysinfo")
def print_full_system_info():
    table = Table(title="Full System Information", show_header=True, header_style="bold cyan")
    table.add_column("Category", style="bold magenta", width=15)
    table.add_column("Metric", style="bold white", width=22)
    table.add_column("Value", style="green")

    # Operating System & Boot
    uname = platform.uname()
    boot_time = datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S")
    table.add_row("System", "OS", f"{uname.system} {uname.release}")
    table.add_row("", "OS Version", uname.version)
    table.add_row("", "Architecture", uname.machine)
    table.add_row("", "Hostname", uname.node)
    table.add_row("", "Boot Time", boot_time)

    # CPU Info
    cpu_details = cpuinfo.get_cpu_info()
    cpufreq = psutil.cpu_freq()
    table.add_section()
    table.add_row("CPU", "Processor", cpu_details.get("brand_raw", uname.processor))
    table.add_row("", "Physical Cores", str(psutil.cpu_count(logical=False)))
    table.add_row("", "Logical Threads", str(psutil.cpu_count(logical=True)))
    if cpufreq:
        table.add_row("", "Max Frequency", f"{cpufreq.max:.2f} MHz")
        table.add_row("", "Current Frequency", f"{cpufreq.current:.2f} MHz")
    table.add_row("", "Total CPU Usage", f"{psutil.cpu_percent(interval=0.5)}%")

    # 3. Memory (RAM & Swap)
    svmem = psutil.virtual_memory()
    table.add_section()
    table.add_row("Memory", "Total RAM", get_size(svmem.total))
    table.add_row("", "Available RAM", get_size(svmem.available))
    table.add_row("", "Used RAM", f"{get_size(svmem.used)} ({svmem.percent}%)")

    try:
        swap = psutil.swap_memory()
        table.add_row("", "Total Swap", get_size(swap.total))
        table.add_row("", "Used Swap", f"{get_size(swap.used)} ({swap.percent}%)")
    except RuntimeError:
        table.add_row("", "Swap Memory", "Unavailable (Windows Perf Counters disabled)")


    # 4. Disk / Storage
    table.add_section()
    for i, partition in enumerate(psutil.disk_partitions()):
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            label = "Storage" if i == 0 else ""
            table.add_row(
                label,
                f"Drive ({partition.mountpoint})",
                f"{get_size(usage.used)} / {get_size(usage.total)} ({usage.percent}%) [{partition.fstype}]"
            )
        except PermissionError:
            continue

    # 5. Network
    table.add_section()
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    mac_addr = ':'.join(['{:02x}'.format((uuid.getnode() >> ele) & 0xff) for ele in range(0, 8*6, 8)][::-1])
    net_io = psutil.net_io_counters()
    table.add_row("Network", "Local IP", local_ip)
    table.add_row("", "MAC Address", mac_addr)
    table.add_row("", "Total Sent", get_size(net_io.bytes_sent))
    table.add_row("", "Total Received", get_size(net_io.bytes_recv))

    console.print(table)
    
def main() -> None:
    run(print_full_system_info)

if __name__ == "__main__":
    #print_full_system_info()
    main()