"""Le serveur, le lanceur macOS et le README annoncent le même port par défaut."""
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def server_port(**extra):
    env = {k: v for k, v in os.environ.items() if k != "SNUM_PORT"} | extra
    return subprocess.run([sys.executable, "-B", "-c", "from veille_snum import web; print(web.PORT)"],
                          cwd=ROOT, env=env, capture_output=True, text=True, check=True).stdout.strip()


class PortUnique(unittest.TestCase):
    def test_meme_port_partout(self):
        port = server_port()
        launcher = (ROOT / "Lancer Veille SNUM.command").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"SNUM_PORT:-(\d+)", launcher), [port])
        self.assertEqual(re.findall(r"ouvrir http://127\.0\.0\.1:(\d+)/", readme), [port])
        self.assertEqual(re.findall(r"stockage associé à `http://127\.0\.0\.1:(\d+)`", readme), [port])

    def test_port_choisi_par_l_utilisateur(self):
        self.assertEqual(server_port(SNUM_PORT="9123"), "9123")


if __name__ == "__main__":
    unittest.main()
