class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed"
        }


import shutil

class DiskSpaceCheck(Check):
    def __init__(self, path="C:/", min_free_percent=15):
        super().__init__("Disk Space")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        total, used, free = shutil.disk_usage(self.path)

        free_percent = (free / total) * 100

        if free_percent < self.min_free_percent:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Free space: {free_percent:.2f}%"
        }
import os

class FolderSizeCheck(Check):
    def __init__(self, folder, max_size_mb=500):
        super().__init__("Folder Size")
        self.folder = folder
        self.max_size_mb = max_size_mb

    def run(self):
        total_size = 0

        for root, dirs, files in os.walk(self.folder):
            for file in files:
                path = os.path.join(root, file)

                try:
                    total_size += os.path.getsize(path)
                except OSError:
                    continue

        size_mb = total_size / (1024 * 1024)

        if size_mb > self.max_size_mb:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {size_mb:.2f} MB"
        }
import os

class LargeFileCheck(Check):
    def __init__(self, folder, threshold_mb=100):
        super().__init__("Large File")
        self.folder = folder
        self.threshold_mb = threshold_mb

    def run(self):
        large_files = []

        for root, dirs, files in os.walk(self.folder):
            for file in files:
                path = os.path.join(root, file)

                try:
                    size_mb = os.path.getsize(path) / (1024 * 1024)

                    if size_mb > self.threshold_mb:
                        large_files.append(file)

                except OSError:
                    continue

        status = "WARN" if large_files else "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Found {len(large_files)} large files"
        }       
