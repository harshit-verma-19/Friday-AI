"""
Test FileDiscovery.
"""

import time

from controllers.desktop.file.file_discovery import FileDiscovery


def main() -> None:

    start = time.perf_counter()

    discovery = FileDiscovery()

    files = discovery.discover()

    elapsed = (time.perf_counter() - start) * 1000

    print(f"Discovered {len(files)} file(s).")

    print(f"Runtime: {elapsed:.2f} ms")

    print()

    for file in files[:30]:
        print(
            f"- {file.name} -> {file.path}"
        )

    print()

    print("FILE DISCOVERY TEST PASSED")


if __name__ == "__main__":
    main()
