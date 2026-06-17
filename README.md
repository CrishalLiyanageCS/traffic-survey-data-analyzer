# Traffic Survey Data Analyzer

A Python application that processes daily road traffic survey data from CSV files, calculates a range of traffic statistics, visualizes hourly vehicle frequency with a histogram, and exports the results to a text file.

## Overview

This tool simulates a real-world traffic analysis workflow: a user selects a survey date, the corresponding CSV dataset is validated and loaded, and the program computes vehicle counts, junction-specific breakdowns, speeding violations, and weather correlation. Results are displayed in the console, visualized in a pop-up histogram window, and appended to a persistent log file for record-keeping.

## Features

- **Input validation** — day/month/year input is validated for range, calendar correctness (including leap years), and matched against an existing dataset file before processing continues.
- **Vehicle statistics** — total vehicles, trucks, electric vehicles, two-wheeled vehicles (motorcycles, scooters, bicycles), and truck percentage.
- **Junction-specific analysis** — vehicle counts filtered by junction (Elm Avenue/Rabbit Road, Hanley Highway/Westway), direction, and turning behavior.
- **Speed monitoring** — counts vehicles recorded travelling over the posted speed limit.
- **Peak hour detection** — identifies the hour with the highest vehicle volume at Hanley Highway/Westway.
- **Weather correlation** — calculates the total number of hours with recorded rainfall during the survey period.
- **Data visualization** — a Tkinter-based histogram window comparing hourly vehicle frequency between the two junctions for the selected date.
- **Persistent logging** — all computed results are appended to `results.txt`, separated by date, so historical runs are preserved across sessions.
- **Multi-dataset support** — users can analyze multiple dates consecutively within a single run.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3 |
| GUI / Visualization | Tkinter |
| Data Input | CSV (built-in file I/O, no external parsing library) |
| Output | Plain text file (`results.txt`) |

No external dependencies are required — the project relies entirely on Python's standard library.

## How It Works

1. The user is prompted for a date (`DD`, `MM`, `YYYY`), which is validated and mapped to a corresponding `traffic_data{DDMMYYYY}.csv` file.
2. The CSV is read and parsed row-by-row into a working dataset.
3. A series of processing functions compute the statistics listed above.
4. Results are printed to the console and a Tkinter window renders a histogram of vehicle frequency per hour, split by junction.
5. The same results are appended to `results.txt`, with each run separated by a divider for readability.
6. The user is asked whether they'd like to analyze another dataset, allowing repeated runs without restarting the program.

## Project Structure

```
traffic-survey-data-analyzer/
├── traffic_analyzer.py          # Main application script
├── traffic_data15062024.csv     # Sample dataset
├── traffic_data16062024.csv     # Sample dataset
├── traffic_data21062024.csv     # Sample dataset
├── results.txt                  # Output log (generated/appended on each run)
├── README.md
└── LICENSE
```

## Getting Started

### Prerequisites
- Python 3.x installed (Tkinter ships with most standard Python installations)

### Running the Program
```bash
python traffic_analyzer.py
```

You'll be prompted to enter a date matching one of the available sample datasets (e.g., `15`, `06`, `2024`). After processing, a histogram window will open, and a summary will print to the console and save to `results.txt`.

## Sample Output

```
data file selected is traffic_data15062024.csv
The total number of vehicles recorded for this date is : 1037
The total number of trucks recorded for this date is : 109
The total number of electric vehicles for this date is : 368
The percentage of total vehicles recorded that are trucks for this date is: 11%
The highest number of vehicles in an hour on Hanley Highway/Westway is :39
The most vehicles through Hanley Highway/Westway were recorded between 18:00 and 19:00
The number of hours of rain for this date is : 0
```

## Sample Visualizations

The application generates a histogram for each analyzed date, comparing hourly traffic volume across both junctions:

- Low-traffic day (16/06/2024) — under 10 vehicles per hour
- Moderate-traffic day (15/06/2024) — peaking around 30–40 vehicles per hour
- High-traffic day (21/06/2024) — peaking around 70+ vehicles per hour


