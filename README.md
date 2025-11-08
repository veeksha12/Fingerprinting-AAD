# Project: Randomized Fingerprinting (Freivald’s Test)

This project implements and analyzes Freivald's randomized algorithm for verifying matrix multiplication ($A \times B = C$) and compares it against the standard deterministic $O(n^3)$ algorithm.

All algorithms are implemented from scratch in Python.

## Project Structure

FREIVALDS_PROJECT/
├── .gitignore
├── README.md
├── requirements.txt
├── run_experiments.py
├── algorithms/
│   ├── __init__.py
│   ├── baseline_multiply.py
│   ├── freivalds_test.py
│   └── utils.py
└── Project_Report.md

## How to Install and Run

This project requires Python 3.x and `matplotlib`.

1.  **Clone the repository:**
    ```bash
    git clone [your-github-repo-url]
    cd FREIVALDS_PROJECT
    ```

2.  **Create a virtual environment (Recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the experiments:**
    ```bash
    python run_experiments.py
    ```

This script will execute all experiments and:
1.  Print the results for Experiment 2 and the Bonus Experiment to the console.
2.  Generate and display a plot for Experiment 1, saving it as `performance_graph.png`.