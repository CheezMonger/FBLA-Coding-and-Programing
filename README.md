# FBLA Coding and Programming

## Install Instructions

1. **Clone the repository** to your computer.
2. **Verify Python is installed:** Open your terminal and run `py --version` (Windows) or `python3 --version` (Mac/Linux). If you get an error, download and install the latest stable version from [python.org](https://python.org), then run the check again.
3. **Open the project folder** in VS Code.
4. **Create a virtual environment:** Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac), search for and select **Python: Create Environment**, and choose **Venv**. If prompted to select dependencies, skip package installation.
5. **Open a terminal:** In VS Code, go to the top menu and click **Terminal > New Terminal**. Ensure your virtual environment is active (you should see `(.venv)` at the start of the prompt). 
   * *Note: If `(.venv)` does not appear, run `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Mac/Linux).*
6. **Install required packages:** Run the following commands in your terminal:
   ```bash
   pip install customtkinter
   pip install customtkinterthemes
   ```
7. **Run the app:** Open `app.py` and click the **Run** button (`▷`) in the top-right corner. If that fails, click the dropdown arrow next to the Run button and select **Run Python File**.
