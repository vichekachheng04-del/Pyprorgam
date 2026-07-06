

import os
import subprocess
import sys

import webview

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEBSITE_FILE = os.path.join(BASE_DIR, "FINALPROJECT", "html", "user.html")
GAME_DIR = os.path.join(BASE_DIR, "PyCharmMiscProject")
GAME_SCRIPT = os.path.join(GAME_DIR, "main", "final project py.py")


class Api:
    """Every method here becomes callable from JavaScript as
    window.pywebview.api.<method_name>(...)"""

    def launch_game(self):
        if not os.path.exists(GAME_SCRIPT):
            return {"ok": False, "message": f"Game script not found at {GAME_SCRIPT}"}
        try:
            # cwd=GAME_DIR matters: the game loads images using paths like
            # "assets/airport.png", so it needs PyCharmMiscProject as its
            # working directory.
            subprocess.Popen([sys.executable, GAME_SCRIPT], cwd=GAME_DIR)
            return {"ok": True, "message": "Game launched!"}
        except Exception as exc:  # noqa: BLE001
            return {"ok": False, "message": f"Could not launch the game: {exc}"}


def main():
    if not os.path.exists(WEBSITE_FILE):
        print(f"WARNING: website file not found at {WEBSITE_FILE}")

    api = Api()
    webview.create_window(
        "PyProgram - Learn Python",
        WEBSITE_FILE,
        js_api=api,
        width=1280,
        height=800,
    )
    webview.start()


if __name__ == "__main__":
    main()
