const textArea = document.getElementById("text");

const wordCount = document.getElementById("wordCount");
const charCount = document.getElementById("charCount");

function updateCount() {

    const text = textArea.value;

    // Count characters
    charCount.textContent = text.length;

    // Count words
    const words = text.trim().split(/\s+/);

    if (text.trim() === "") {
        wordCount.textContent = 0;
    } else {
        wordCount.textContent = words.length;
    }
}

// Update count whenever user types
textArea.addEventListener("input", updateCount);

// Update count when page loads
updateCount();
// Clear Text Button

const clearBtn = document.getElementById("clearBtn");

clearBtn.addEventListener("click", function () {

    textArea.value = "";

    updateCount();

    textArea.focus();

});
// Copy Corrected Text

const copyBtn = document.getElementById("copyBtn");

if (copyBtn) {

    copyBtn.addEventListener("click", async function () {

        const correctedText =
            document.getElementById("correctedText").innerText;

        try {
            await navigator.clipboard.writeText(correctedText);

            document.getElementById("copyMessage").textContent =
                "Copied successfully!";

        } catch (error) {

            document.getElementById("copyMessage").textContent =
                "Unable to copy text.";

        }

    });

}
// Download Corrected Text

const downloadBtn = document.getElementById("downloadBtn");

if (downloadBtn) {

    downloadBtn.addEventListener("click", function () {

        const correctedText =
            document.getElementById("correctedText").innerText;

        const blob = new Blob(
            [correctedText],
            { type: "text/plain" }
        );

        const link = document.createElement("a");

        link.href = URL.createObjectURL(blob);
        link.download = "Grammify_Corrected_Text.txt";

        link.click();

        URL.revokeObjectURL(link.href);

    });

}
// Grammar Error Highlighting

const highlightedText = document.getElementById("highlightedText");

if (highlightedText) {

    const originalText = highlightedText.textContent;

    const errors = JSON.parse(
        highlightedText.dataset.errors || "[]"
    );

    // Sort errors by their position
    errors.sort((a, b) => a.offset - b.offset);

    let currentPosition = 0;

    const fragment = document.createDocumentFragment();

    errors.forEach(function (error) {

        const start = error.offset;
        const end = start + error.length;

        // Ignore overlapping or invalid positions
        if (
            start < currentPosition ||
            start < 0 ||
            end > originalText.length
        ) {
            return;
        }

        // Add normal text before the error
        fragment.appendChild(
            document.createTextNode(
                originalText.slice(currentPosition, start)
            )
        );

        // Create highlighted error
        const errorSpan = document.createElement("span");

        errorSpan.className = "grammar-error";
        errorSpan.textContent = originalText.slice(start, end);
        errorSpan.title = error.message;
        errorSpan.addEventListener("click", function () {

    let details = "Error: " + error.message;

    if (error.suggestions && error.suggestions.length > 0) {

        details += "\nSuggestions: " +
            error.suggestions.join(", ");

    }

    if (error.rule) {

        details += "\nExplanation: " + error.rule;

    }

    alert(details);

});

        fragment.appendChild(errorSpan);

        currentPosition = end;

    });

    // Add remaining text
    fragment.appendChild(
        document.createTextNode(
            originalText.slice(currentPosition)
        )
    );

    highlightedText.replaceChildren(fragment);
}