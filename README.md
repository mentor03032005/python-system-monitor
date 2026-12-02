# Python Health Monitor

A Python-based system monitoring tool that checks disk space, folder size, and large files. It saves monitoring results in a JSON history file and provides a summary of previous checks.

## Features

- Checks available disk space.
- Monitors folder size.
- Detects large files.
- Uses JSON configuration.
- Saves monitoring history with timestamps.
- Keeps the latest 50 monitoring records.
- Displays results with status indicators: OK, WARN, and FAIL.
- Supports a monitoring summary through the command line.

## Project Structure

```text
python-health-monitor/
│
├── main.py
├── checks.py
├── config.py
├── config.json
├── history.py
├── summary.py
├── history.json
└── README.md
```

## Requirements

- Python 3
- No external Python packages required.

## How to Run

Run the system monitor:

```bash
python main.py
```

View the monitoring summary:

```bash
python main.py --summary
```

## Configuration

Edit `config.json` to change the monitoring settings:

- `disk_path`: Drive to monitor.
- `min_free_percent`: Minimum free disk space percentage.
- `folder_path`: Folder to monitor.
- `max_folder_size_mb`: Maximum allowed folder size in MB.
- `large_file_threshold_mb`: File size threshold in MB.

## Monitoring History

Each monitoring run is saved in `history.json`, including its timestamp, check names, statuses, and details.

The program retains the latest 50 monitoring records.

## Technologies Used

- Python
- JSON
- Object-Oriented Programming
- Command-line arguments
- File and directory management

## Author

Qsonu Afamefna Jonathan
