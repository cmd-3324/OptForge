
import pulumi

import pulumi_command as cmd
from ptemp import WSLProject

config = pulumi.Config()

conn = cmd.remote.ConnectionArgs(
   host=config.get("host"),
   user = config.get("wslUser"),
   password = pulumi.Config().require_secret("wslpassword"),
)
url = 'https://github.com/cmd-3324/OptForge'
# Using pth in venv
optforge = WSLProject("OptForge", conn, url)

