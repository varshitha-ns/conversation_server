# Call Transcript Analyzer

This is a simple Flask web application that analyzes customer call transcripts using the Groq API. It provides a simple web interface to submit a transcript, view the summary and sentiment analysis, and saves the results to a CSV file.

## Features

- **Web Interface**: A simple and clean UI for submitting call transcripts.
- **Groq API Integration**: Uses the Groq API to summarize the conversation and analyze sentiment.
- **CSV Export**: Automatically saves the transcript, summary, and sentiment to a `call_analysis.csv` file.

## Project Structure

```
.
├── app
│   ├── __init__.py
│   ├── csv_utils.py
│   ├── groq_client.py
│   └── routes.py
├── templates
│   ├── index.html
│   └── result.html
├── run.py
├── requirements.txt
└── README.md
```

## Setup and Usage

### 1. Clone the Repository

Clone this repository to your local machine:

```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Create and Activate a Virtual Environment

It is highly recommended to use a virtual environment to manage the project's dependencies.

**On Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS and Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages using pip:

```bash
pip install -r requirements.txt
```

### 4. Set the Groq API Key

This application requires a Groq API key to function. You need to set it as an environment variable named `GROQ_API_KEY`.

**On Windows (Command Prompt):**

```bash
set GROQ_API_KEY=your_api_key_here
```

**On Windows (PowerShell):**

```bash
$env:GROQ_API_KEY="your_api_key_here"
```

**On macOS and Linux:**

```bash
export GROQ_API_KEY='your_api_key_here'
```

> **Note:** For a more permanent solution, you can add the environment variable to your system's configuration or use a `.env` file with a library like `python-dotenv`.

### 5. Run the Application

Start the Flask development server by running the `run.py` script:

```bash
python run.py
```

The application will be available at [http://127.0.0.1:5000](http://127.0.0.1:5000).

### 6. How to Use

1.  Open your web browser and navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000).
2.  Paste a customer call transcript into the text area.
3.  Click the "Analyze" button.
4.  The application will display the summary and sentiment of the transcript.
5.  The results will also be saved to a file named `call_analysis.csv` in the project's root directory.
