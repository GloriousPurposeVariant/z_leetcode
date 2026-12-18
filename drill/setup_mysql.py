"""Install dependencies, start local MySQL, and load the cleaned CSV."""

from pathlib import Path
import secrets
import subprocess
import sys

DIRECTORY = Path(__file__).resolve().parent


def main():
    env_path = DIRECTORY / ".env"
    if not env_path.exists():
        env_path.write_text(
            "MYSQL_HOST=127.0.0.1\n"
            "MYSQL_PORT=3307\n"
            "MYSQL_DATABASE=oil_trading\n"
            "MYSQL_USER=oil_loader\n"
            f"MYSQL_PASSWORD={secrets.token_hex(24)}\n"
            f"MYSQL_ROOT_PASSWORD={secrets.token_hex(24)}\n",
            encoding="utf-8",
        )
        print("Created drill/.env with local database credentials.", flush=True)

    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", str(DIRECTORY / "requirements.txt")],
        check=True,
    )
    subprocess.run(
        ["docker", "compose", "--env-file", str(env_path),
         "-f", str(DIRECTORY / "compose.yaml"),
         "up", "-d", "--wait", "--wait-timeout", "180"],
        check=True,
    )
    subprocess.run([sys.executable, str(DIRECTORY / "03_load_mysql.py")], check=True)


if __name__ == "__main__":
    main()
