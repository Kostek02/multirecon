"""Interactive menu loop for the research console."""

from __future__ import annotations

from mrf.console.dispatch import dispatch_choice
from mrf.console.display import render_landing_page
from mrf.console.status import collect_status


def run_menu() -> int:
    while True:
        status = collect_status()
        print(render_landing_page(status))
        print()
        choice = input("Select action: ").strip()
        if choice == "0":
            print("Goodbye.")
            return 0
        result = dispatch_choice(choice, status)
        if result is not None and result != 0:
            print(f"Command exited with code {result}.")
        print()
        input("Press Enter to continue...")
