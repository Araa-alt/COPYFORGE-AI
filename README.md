# COPYFORGE-AI

### Your AI-Powered Copywriting Assistant

COPYFORGE-AI is a Python-based command-line application that uses Google's Gemini API to transform ordinary text into engaging, platform-specific copy.

Choose a tone, select a target platform, specify the desired length, and let AI rewrite your content while preserving its original meaning.

## Features

- **AI-Powered Copywriting:** Generate rewritten content using the Gemini API.
- **10 Writing Tones:** Professional, Casual, Playful, Persuasive, Friendly, Witty, Formal, Emotional, Luxury, and Minimalist.
- **5 Target Platforms:** Instagram, LinkedIn, X, Facebook, and Email.
- **Custom Output Lengths:** Short, Medium, and Long.
- **Regeneration:** Generate another version or experiment with a different tone.
- **Save Generated Copy:** Store generated content as text files.
- **Copy History:** View previously saved outputs.
- **Input Validation:** Validate text, tone, platform, and output length.
- **Retry Handling:** Automatically retry selected temporary Gemini API errors.
- **Asynchronous Generation:** Support asynchronous and concurrent copy generation through the Python modules.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- python-dotenv
- unittest

## Project Structure

```text
COPYFORGE-AI/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── schemas.py
│   ├── gemini_client.py
│   ├── copywriter.py
│   ├── platform_rules.py
│   ├── file_manager.py
│   └── history_manager.py
│
└── tests/
    ├── test_copywriter.py
    ├── test_gemini.py
    ├── test_retry.py
    └── test_file_manager.py
```

**Note:** The `.env` file, `.venv/` virtual environment, and `outputs/` directory are created or maintained locally and excluded from version control.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Araa-alt/COPYFORGE-AI.git
cd COPYFORGE-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Obtain an API key through Google AI Studio.

**Important:** Never upload your `.env` file or expose your API key publicly.

## Running the Application

Start COPYFORGE-AI using:

```bash
python main.py
```

Follow the interactive command-line prompts to:

1. Enter your original text.
2. Choose a writing tone.
3. Select a target platform.
4. Choose the desired output length.
5. Generate and review your rewritten copy.
6. Save the generated result if desired.

Previously saved copies can be accessed through the application's main menu.

## Running Tests

Run the complete automated test suite:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Copywriting functionality
- Input validation
- Synchronous and asynchronous generation
- Concurrent generation
- Gemini API connectivity
- Retry handling
- File saving and copy history

**Latest test result:** 21 tests passed.

## Output Storage

Generated copies are stored as `.txt` files inside the `outputs/` directory.

Each saved file includes generation details such as the selected platform, tone, output length, date, and generated content.

The output directory is excluded from Git version control.

## AI Model

COPYFORGE-AI currently uses Google's Gemini model:

`gemini-3.5-flash-lite`

## Project Objective

This project was developed as part of an AI/ML internship assignment to explore API integration, prompt engineering, text transformation, asynchronous programming, input validation, error handling, and file management using Python.

---

Developed as part of the DecodeLabs AI/ML Internship.