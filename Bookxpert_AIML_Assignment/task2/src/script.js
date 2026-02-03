const API_URL = "http://127.0.0.1:8000/generate_recipe";

// Allow Enter key to submit
document.getElementById('ingredientsInput').addEventListener('keypress', function (event) {
    if (event.key === 'Enter') {
        getRecipe();
    }
});

async function getRecipe() {
    const input = document.getElementById('ingredientsInput');
    const ingredients = input.value.trim();

    if (!ingredients) {
        showError('Please enter some ingredients!');
        return;
    }

    // Add user message to chat
    addMessage(ingredients, 'user');

    // Clear input
    input.value = '';

    // Show loading state
    setLoading(true);

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ ingredients: ingredients })
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        const recipe = data.response || 'No recipe found.';

        // Add bot response to chat
        addMessage(recipe, 'bot');

    } catch (error) {
        console.error('Error:', error);

        if (error.message.includes('Failed to fetch')) {
            showError('Could not connect to the API. Make sure run_api.py is running on port 8000!');
        } else {
            showError(`Error: ${error.message}`);
        }
    } finally {
        setLoading(false);
    }
}

function addMessage(text, type) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}-message`;

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';

    if (type === 'user') {
        contentDiv.innerHTML = `<strong>You:</strong> ${escapeHtml(text)}`;
    } else {
        contentDiv.innerHTML = `<strong>ChefBot:</strong> ${formatRecipe(text)}`;
    }

    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);

    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function showError(message) {
    const chatMessages = document.getElementById('chatMessages');
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error-message';
    errorDiv.textContent = message;
    chatMessages.appendChild(errorDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function setLoading(isLoading) {
    const button = document.getElementById('sendButton');
    const buttonText = document.getElementById('buttonText');
    const buttonLoader = document.getElementById('buttonLoader');

    button.disabled = isLoading;

    if (isLoading) {
        buttonText.classList.add('hidden');
        buttonLoader.classList.remove('hidden');
    } else {
        buttonText.classList.remove('hidden');
        buttonLoader.classList.add('hidden');
    }
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function formatRecipe(text) {
    // Convert newlines to <br> and preserve formatting
    let formatted = escapeHtml(text).replace(/\n/g, '<br>');

    // Highlight numbered steps (1., 2., 3., etc.)
    formatted = formatted.replace(/(\d+\.\s)/g, '<br><strong>$1</strong>');

    // Highlight common recipe keywords
    formatted = formatted.replace(/\b(Ingredients?|Instructions?|Steps?|Method|Directions?|Recipe):/gi,
        '<br><br><strong style="color: #8b7355; font-size: 1.1em;">$1:</strong><br>');

    // Clean up multiple <br> tags
    formatted = formatted.replace(/(<br>\s*){3,}/g, '<br><br>');

    return formatted;
}
