import shlex
import unittest
from unittest.mock import patch

from personal_context.home_mcp_server import run, ssh_command


class HomeTransportTests(unittest.TestCase):
    def setUp(self):
        self.env = {"PERSONAL_CONTEXT_HOME_MAC": "example@mac.example",
                    "PERSONAL_CONTEXT_HOME_SERVER": "/opt/example/Apple Home/server.py"}

    def test_requires_explicit_mac_and_server(self):
        for env in ({}, {"PERSONAL_CONTEXT_HOME_MAC": "example@mac.example"}):
            with self.assertRaises(ValueError):
                ssh_command(env)

    def test_rejects_ssh_options_and_shell_in_target(self):
        for target in ("-oProxyCommand=bad", "user@host;bad", "user@host\n", "user@host/x"):
            with self.subTest(target=target), self.assertRaises(ValueError):
                ssh_command({**self.env, "PERSONAL_CONTEXT_HOME_MAC": target})

    def test_quotes_remote_paths_as_two_literal_arguments(self):
        path = "/opt/example/$(touch bad); ' Home/server.py"
        command = ssh_command({**self.env, "PERSONAL_CONTEXT_HOME_SERVER": path})
        self.assertEqual(shlex.split(command[-1]), ["exec", "/usr/bin/python3", path])

    def test_rejects_relative_paths_and_control_characters(self):
        for key in ("PERSONAL_CONTEXT_HOME_SERVER", "PERSONAL_CONTEXT_HOME_PYTHON"):
            for value in ("server.py", "/tmp/server\n.py", "/tmp/server\0.py"):
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    ssh_command({**self.env, key: value})

    def test_preserves_host_verification_and_disables_forwarding(self):
        command = ssh_command(self.env)
        for value in ("BatchMode=yes", "StrictHostKeyChecking=yes", "ForwardAgent=no",
                      "ClearAllForwardings=yes", "ConnectTimeout=10", "ServerAliveCountMax=2"):
            self.assertIn(value, command)

    def test_exec_preserves_stdio_and_exit_without_replay(self):
        with patch.dict("os.environ", self.env, clear=True), patch("os.execv") as execute:
            run()
        command = ssh_command(self.env)
        execute.assert_called_once_with(command[0], command)
