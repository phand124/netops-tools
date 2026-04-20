from pathlib import Path
from dotenv import load_dotenv

def load_topology_env(topology_path: str | Path) -> None:
    env_file = Path(topology_path) / ".env"
    if not env_file.exists():
        raise FileNotFoundError(f"No .env found at {env_file}")
    load_dotenv(env_file)
