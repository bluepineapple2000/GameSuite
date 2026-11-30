import os
import sys
from pathlib import Path

import django


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent / "mySite"))
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mySite.settings")
    django.setup()

    from gameAI.service import GenerationError, generate

    try:
        print(generate("question", "travel", []))
    except GenerationError as error:
        raise SystemExit(str(error)) from None


if __name__ == "__main__":
    main()
