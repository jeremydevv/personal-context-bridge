"""Run the separately scoped Apple Home MCP on its authorized Mac over SSH.

The upstream server and HomeKit bearer token stay on the Mac. This transport
does not collect Home state, retry physical controls, or enqueue offline work.
"""

import os
import re
import shlex


def ssh_command(environment=None):
    env = os.environ if environment is None else environment
    target = env.get("PERSONAL_CONTEXT_HOME_MAC", "")
    python = env.get("PERSONAL_CONTEXT_HOME_PYTHON", "/usr/bin/python3")
    server = env.get("PERSONAL_CONTEXT_HOME_SERVER", "")
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*@[A-Za-z0-9][A-Za-z0-9.-]*", target):
        raise ValueError("PERSONAL_CONTEXT_HOME_MAC must be user@host")
    for value in (python, server):
        if not value.startswith("/") or any(ord(char) < 32 or ord(char) == 127 for char in value):
            raise ValueError("Apple Home Python and server paths must be absolute without control characters")
    return [
        "/usr/bin/ssh", "-T", "-o", "BatchMode=yes",
        "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=10",
        "-o", "ServerAliveInterval=10", "-o", "ServerAliveCountMax=2",
        "-o", "ForwardAgent=no", "-o", "ClearAllForwardings=yes",
        target, "exec " + shlex.join([python, server]),
    ]


def run():
    command = ssh_command()
    os.execv(command[0], command)


if __name__ == "__main__":
    run()
