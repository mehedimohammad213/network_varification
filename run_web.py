"""Start the Network Verification web UI."""

from pathlib import Path

import uvicorn


if __name__ == "__main__":
    repo = Path(__file__).resolve().parent
    uvicorn.run(
        "app:app",
        app_dir=str(repo / "packages" / "network-api"),
        host="127.0.0.1",
        port=8000,
        reload=False,
    )
