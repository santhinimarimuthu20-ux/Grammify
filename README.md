# Grammify – An NLP-Based Intelligent Grammar Correction System

Grammify is a web-based English grammar correction application. Users can enter or paste English text and receive grammar and spelling feedback, correction suggestions, and an automatically corrected version of the text.

## Screenshots

### Homepage and Writing Editor
![Grammify homepage](screenshots/01-homepage.png)

### Grammar Score
![Grammar score](screenshots/02-grammar-score.png)

### Corrected Text and Detected Errors
![Corrected text and errors](screenshots/03-corrected-text-and-errors.png)

### Error Details and Suggestions
![Error details and suggestions](screenshots/04-error-details-and-suggestions.png)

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

The `screenshots/` folder contains screenshots of the application. Keep it alongside this README file so the images appear correctly.

## Run Locally

Install the required packages:

```bash
pip install -r requirements.txt
```

Start the Flask application:

```bash
python app.py
```

Open this address in your browser:

```text
http://127.0.0.1:5000
```

## Requirements

```text
flask
requests
```

## Author

grammify author-Santhini.

