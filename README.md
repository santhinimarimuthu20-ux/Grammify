# Grammify – An NLP-Based Intelligent Grammar Correction System

Grammify is a web-based English grammar correction application. Users can enter or paste English text and receive grammar and spelling feedback, correction suggestions, and an automatically corrected version of the text.

## Features

- English grammar checking
- Spelling and typo detection
- Punctuation and capitalization feedback
- Suggested corrections for detected issues
- Automatically corrected text
- Estimated grammar score out of 100
- Highlighting of detected errors
- Word and character counter
- Clear text option
- Copy corrected text
- Download corrected text as a text file

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- LanguageTool Public HTTP API

## How It Works

1. The user enters English text in the writing editor.
2. The Flask backend sends the text to the LanguageTool API.
3. The API returns detected issues, explanations, and possible replacements.
4. Grammify displays the detected errors and suggestions.
5. The application generates a corrected version of the submitted text and displays an estimated grammar score.

**Note:** Grammar checking is provided through the LanguageTool API. The score is an application-generated estimate based on detected issues; it is not an official language proficiency score. Internet access is required for API checking.

## Project Structure

```text
Grammify/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python app.py
```

Open in your browser:

```text
http://127.0.0.1:5000
```

## Requirements

```text
flask
requests
```

## Author

Grammify Author-Santhini.

## Screenshots

### 1. Grammify Homepage
![Grammify homepage](screenshots/screenshot_01.png)

### 2. Writing Editor
![Writing editor](screenshots/screenshot_02.png)

### 3. Text Input Example
![Text input example](screenshots/screenshot_03.png)

### 4. Grammar Score and Original Text
![Grammar score and original text](screenshots/screenshot_04.png)

### 5. Corrected Text and Detected Errors
![Corrected text and detected errors](screenshots/screenshot_05.png)

### 6. Error Details and Suggestions
![Error details and suggestions](screenshots/screenshot_06.png)
