# Formano - Blood Bank Web App

This is a simple web application for managing blood donors and patients.

## For my Windows Friend

Follow these steps exactly.

### 1. Get the necessary tools

*   **Python:** If you don't have it, download and install it from [python.org](https://www.python.org/downloads/). Make sure to check the box that says "Add Python to PATH" during installation.
*   **Git:** If you don't have it, download and install it from [git-scm.com](https://git-scm.com/downloads).

### 2. Get the code

1.  Open the **Command Prompt** (search for `cmd` in the Start Menu).
2.  Clone the project by running this command:
    ```bash
    git clone https://github.com/LokajithPT/formano.git
    ```
3.  Go into the project folder:
    ```bash
    cd formano
    ```

### 3. Set up the project

1.  Create a virtual environment (a special folder for this project's stuff):
    ```bash
    python -m venv venv
    ```
2.  Activate the virtual environment:
    ```bash
    .\venv\Scripts\activate
    ```
    Your command prompt should now have `(venv)` at the beginning of the line.

3.  Install the necessary Python packages:
    ```bash
    pip install -r requirements.txt
    ```

### 4. Run the application

1.  Make sure you are in the `formano` folder and the virtual environment is active.
2.  Run this command:
    ```bash
    flask run
    ```
3.  Open your web browser and go to: `http://127.0.0.1:5000`

You should now see the application running!

### 5. Stopping the application

To stop the application, go back to the Command Prompt and press `Ctrl + C`.
To deactivate the virtual environment, just run:
```bash
deactivate
```
