# Name Matching System

A Python-based system that matches user-inputted names against a dataset using the Levenshtein distance algorithm (via `RapidFuzz`).

## Project Overview
This project provides a simple web interface to find the most similar names from a curated list. It is built with:
- **Python**: Core logic.
- **Streamlit**: Web interface.
- **RapidFuzz**: High-performance string matching library.

## Prerequisites
- **Python 3.8+** installed on your system.
- An internet connection (to install dependencies).

## Installation & Setup

1.  **Navigate to the project directory:**
    ```bash
    cd name_matching_project
    ```

2.  **Install Dependencies:**
    You can install the required libraries using pip:
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

### Option 1: Using the Batch Script (Windows)
Double-click the `run_app.bat` file in the project folder. This will automatically install dependencies and launch the app.

### Option 2: Manual Execution
Run the following command in your terminal:
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## Usage & Verification

1.  **Enter a Name**: Type a name into the input box (e.g., "Gita").
2.  **View Results**: The system will display the "Best Match" and a ranked list of other similar names.

### Sample Input / Expected Output

**Test Case 1:**
- **Input**: `Gitu`
- **Expected Match**: `Gitu` (Score: 100.0) or `Gita` (High Score)

**Test Case 2:**
- **Input**: `Jhon`
- **Expected Match**: `John` (Score > 90)

**Test Case 3:**
- **Input**: `Liz`
- **Expected Match**: `Liz` (Score: 100.0) or `Elizabeth` (Partial match score)

## Files Description
- `app.py`: Main Streamlit application file.
- `matcher.py`: Core logic for fuzzy string matching.
- `dataset.py`: Contains the list of names database.
- `requirements.txt`: List of Python dependencies.
- `run_app.bat`: Helper script for one-click launch on Windows.
