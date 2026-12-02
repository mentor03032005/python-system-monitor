
import argparse

from checks import (
    DiskSpaceCheck,
    FolderSizeCheck,
    LargeFileCheck
)

from config import load_config
from history import save_history
from summary import show_summary


def main():
    parser = argparse.ArgumentParser(
        description="Python System Monitor"
    )

    parser.add_argument(
        "--summary",
        action="store_true",
        help="Show monitoring history summary"
    )

    args = parser.parse_args()

    if args.summary:
        show_summary()
        return

    config = load_config()

    checks = [
        DiskSpaceCheck(
            config["disk_path"],
            config["min_free_percent"]
        ),
        FolderSizeCheck(
            config["folder_path"],
            config["max_folder_size_mb"]
        ),
        LargeFileCheck(
            config["folder_path"],
            config["large_file_threshold_mb"]
        )
    ]

    colors = {
        "OK": "\033[92m",
        "WARN": "\033[93m",
        "FAIL": "\033[91m"
    }

    reset = "\033[0m"
    results = []

    for check in checks:
        result = check.run()
        results.append(result)

        color = colors.get(result["status"], reset)

        print(
            f'{color}{result["status"]}: '
            f'{result["name"]} - '
            f'{result["detail"]}{reset}'
        )

    save_history(results)

    print("\nHistory saved successfully!")


if __name__ == "__main__":
    main()
