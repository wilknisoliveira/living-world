"""Teste local em dois clones descartáveis, sem acesso ao GitHub."""

import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("reserva.py")


def run(path, *args, check=True):
    return subprocess.run(args, cwd=path, check=check, capture_output=True, text=True)


def reserve(path, action, *args):
    return run(path, sys.executable, "-B", SCRIPT, action, "2", *args, check=False)


class TestReserva(unittest.TestCase):
    def test_concorrencia_e_retomada(self):
        with tempfile.TemporaryDirectory(dir=SCRIPT.parents[1]) as tmp:
            root = Path(tmp)
            run(root, "git", "init", "--bare", "remote.git")
            clones = [root / "a", root / "b"]
            for path in clones:
                run(root, "git", "clone", "remote.git", path)
                run(path, "git", "config", "user.email", "teste@example.invalid")
                run(path, "git", "config", "user.name", "Teste")
                run(path, "git", "commit", "--allow-empty", "-m", "base")

            previous = None
            with ThreadPoolExecutor(2) as pool:
                for _ in range(10):
                    results = list(pool.map(lambda p: reserve(p, "reservar"), clones))
                    winners = [r for r in results if r.returncode == 0]
                    self.assertEqual(len(winners), 1, [r.stderr for r in results])
                    sha = winners[0].stdout.split()[-1]
                    self.assertNotEqual(sha, previous)
                    self.assertNotEqual(reserve(clones[1], "reservar").returncode, 0)
                    stale = previous or "0" * 40
                    for action in ("liberar", "verificar"):
                        self.assertNotEqual(reserve(clones[0], action, stale).returncode, 0)
                    # Outro processo recupera o SHA registrado antes da interrupção.
                    self.assertEqual(reserve(clones[1], "verificar", sha).returncode, 0)
                    self.assertEqual(reserve(clones[1], "liberar", sha).returncode, 0)
                    self.assertTrue(reserve(clones[0], "consultar").stdout.startswith("livre "))
                    previous = sha
            for path in clones:
                self.assertEqual(run(path, "git", "status", "--porcelain").stdout, "")


if __name__ == "__main__":
    unittest.main()
