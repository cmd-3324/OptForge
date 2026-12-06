
import pulumi

import pulumi_command as cmd
from ptemp import WSLProject, conn

config = pulumi.Config()

url = 'https://github.com/cmd-3324/OptForge'
# Using pth in venv
optforge = WSLProject("OptForge", conn, url)

