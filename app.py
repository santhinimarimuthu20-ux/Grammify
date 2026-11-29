from flask import Flask, render_template, request
import requests
import re

app = Flask(__name__)

LANGUAGE_TOOL_URL = "https://api.languagetool.org/v2/check"


def detect_punctuation_errors(text):
    errors = []

    # 1. Missing punctuation at the end of text
    stripped_text = text.rstrip()

    if stripped_text and stripped_text[-1] not in ".!?":
        position = len(stripped_text)

        errors.append({
            "message": "Missing punctuation at the end of the text.",
            "replacements": [{"value": "."}],
            "offset": position,
            "length": 0,
            "context": {"text": text},
            "rule": {
                "id": "CUSTOM_MISSING_PUNCTUATION",
                "description": "Add a full stop at the end.",
                "category": {"name": "Punctuation"}
            }
        })

    # 2. Unnecessary spaces before punctuation
    for match in re.finditer(r"\s+([,.!?;:])", text):
        errors.append({
            "message": "Unnecessary space before punctuation.",
            "replacements": [{"value": match.group(1)}],
            "offset": match.start(),
            "length": match.end() - match.start(),
            "context": {"text": text},
            "rule": {
                "id": "CUSTOM_SPACE_BEFORE_PUNCTUATION",
                "description": "Remove the extra space.",
                "category": {"name": "Punctuation"}
            }
        })

    # 3. Repeated punctuation
    for match in re.finditer(r"([!?.,])\1+", text):
        punctuation = match.group(1)

        errors.append({
            "message": "Repeated punctuation marks detected.",
            "replacements": [{"value": punctuation}],
            "offset": match.start(),
            "length": len(match.group()),
            "context": {"text": text},
            "rule": {
                "id": "CUSTOM_REPEATED_PUNCTUATION",
                "description": "Use a single punctuation mark.",
                "category": {"name": "Punctuation"}
            }
        })

    return errors


def calculate_grammar_score(matches, word_count):

    if word_count == 0:
        return 100

    total_deduction = 0

    for match in matches:
        rule = match.get("rule", {})
        category = rule.get("category", {}).get("name", "").lower()
        rule_id = rule.get("id", "").lower()

        if "punctuation" in category:
            total_deduction += 2

        elif any(word in category or word in rule_id
                 for word in ["misspell", "typo", "spelling"]):
            total_deduction += 3

        elif "grammar" in category:
            total_deduction += 5

        elif "style" in category:
            total_deduction += 1

        else:
            total_deduction += 2

    deduction = total_deduction * (20 / max(word_count, 20))

    return max(0, min(100, round(100 - deduction)))


def correct_text(original_text, matches):

    corrected_text = original_text
    valid_matches = []

    sorted_matches = sorted(
        matches,
        key=lambda item: (
            item.get("offset", 0),
            item.get("length", 0)
        )
    )

    last_end = -1

    for match in sorted_matches:

        start = match.get("offset", -1)
        length = match.get("length", 0)
        end = start + length

        replacements = match.get("replacements", [])

        if (
            start < 0
            or length < 0
            or end > len(original_text)
            or not replacements
        ):
            continue

        if start < last_end:
            continue

        valid_matches.append(match)
        last_end = end

    for match in reversed(valid_matches):

        start = match["offset"]
        end = start + match["length"]

        replacement = match["replacements"][0]["value"]

        corrected_text = (
            corrected_text[:start]
            + replacement
            + corrected_text[end:]
        )

    return corrected_text


def extract_errors(matches):

    errors = []

    for match in matches:

        rule = match.get("rule", {})
        category = rule.get("category", {})

        errors.append({
            "message": match.get("message", "Language error detected."),

            "suggestions": [
                item.get("value", "")
                for item in match.get("replacements", [])[:3]
            ],

            "context": match.get("context", {}).get("text", ""),

            "rule": rule.get("description", ""),

            "category": category.get("name", "General"),

            "offset": match.get("offset", 0),

            "length": match.get("length", 0)
        })

    return errors


@app.route("/", methods=["GET", "POST"])
def home():

    original_text = ""
    corrected_text = ""
    errors = []
    grammar_score = 100

    if request.method == "POST":

        original_text = request.form.get("text", "").strip()

        if original_text:

            matches = []

            # LanguageTool API checking
            try:
                response = requests.post(
                    LANGUAGE_TOOL_URL,
                    data={
                        "text": original_text,
                        "language": "en-US"
                    },
                    timeout=30
                )

                response.raise_for_status()

                result = response.json()

                matches = result.get("matches", [])

            except requests.Timeout:
                errors.append({
                    "message": "Grammar checking timed out. Please try again.",
                    "suggestions": [],
                    "context": "",
                    "rule": "",
                    "category": "Connection Error",
                    "offset": 0,
                    "length": 0
                })

            except requests.RequestException:
                errors.append({
                    "message": "Unable to connect to LanguageTool. Check your internet connection.",
                    "suggestions": [],
                    "context": "",
                    "rule": "",
                    "category": "Connection Error",
                    "offset": 0,
                    "length": 0
                })

            except (ValueError, TypeError):
                errors.append({
                    "message": "Unable to process the LanguageTool response.",
                    "suggestions": [],
                    "context": "",
                    "rule": "",
                    "category": "Processing Error",
                    "offset": 0,
                    "length": 0
                })

            # Additional punctuation checking
            punctuation_errors = detect_punctuation_errors(original_text)

            # Combine API errors and custom punctuation errors
            matches.extend(punctuation_errors)

            # Generate corrected text
            corrected_text = correct_text(
                original_text,
                matches
            )

            # Extract all errors
            errors.extend(extract_errors(matches))

            # Calculate estimated grammar score
            word_count = len(original_text.split())

            grammar_score = calculate_grammar_score(
                matches,
                word_count
            )

    return render_template(
        "index.html",
        original_text=original_text,
        corrected_text=corrected_text,
        errors=errors,
        grammar_score=grammar_score
    )


if __name__ == "__main__":
    app.run(debug=True)