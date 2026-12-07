document.addEventListener("DOMContentLoaded", () => {
    const inputElement = document.getElementById("input-message");
    const sendBtn = document.getElementById("send-button");
    const welcomeTime = document.getElementById("welcome-time");

    if (welcomeTime) {
        welcomeTime.innerText = getCurrentTime();
    }

    if (sendBtn) {
        sendBtn.addEventListener("click", sendMessage);
    }

    if (inputElement) {
        inputElement.addEventListener("keypress", (e) => {
            if (e.key === "Enter") {
                sendMessage();
            }
        });
        inputElement.focus();
    }
});

function getCurrentTime() {
    const now = new Date();
    return now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

function quickSend(text) {
    const input = document.getElementById("input-message");
    if (!input) return;
    input.value = text;
    sendMessage();
}

function sendMessage() {
    const input = document.getElementById("input-message");
    const message = input.value.trim();
    if (!message) return;

    appendMessage("user", message);
    input.value = "";

    showTypingIndicator();

    const rootUrl = (typeof $SCRIPT_ROOT !== 'undefined' && $SCRIPT_ROOT) ? $SCRIPT_ROOT : "";

    fetch(rootUrl + "/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    })
    .then((res) => {
        if (!res.ok) {
            throw new Error("Network response was not ok");
        }
        return res.json();
    })
    .then((data) => {
        removeTypingIndicator();
        appendMessage("bot", data.answer);
    })
    .catch((err) => {
        console.error("Error communicating with bot:", err);
        removeTypingIndicator();
        appendMessage("bot", "I'm having a slight trouble connecting right now, but remember that you are not alone. Please try again in a moment.");
    });
}

function appendMessage(sender, text) {
    const container = document.getElementById("chat-messages");
    if (!container) return;

    const messageWrapper = document.createElement("div");
    messageWrapper.className = `message ${sender}`;

    const contentDiv = document.createElement("div");
    contentDiv.className = "message-content";
    contentDiv.innerText = text;

    const timeSpan = document.createElement("span");
    timeSpan.className = "message-time";
    timeSpan.innerText = getCurrentTime();

    messageWrapper.appendChild(contentDiv);
    messageWrapper.appendChild(timeSpan);
    container.appendChild(messageWrapper);

    container.scrollTop = container.scrollHeight;
}

function showTypingIndicator() {
    const container = document.getElementById("chat-messages");
    if (!container || document.getElementById("typing-indicator")) return;

    const typingDiv = document.createElement("div");
    typingDiv.className = "message bot";
    typingDiv.id = "typing-indicator";

    typingDiv.innerHTML = `
        <div class="typing-indicator">
            <span class="typing-dot"></span>
            <span class="typing-dot"></span>
            <span class="typing-dot"></span>
        </div>
    `;

    container.appendChild(typingDiv);
    container.scrollTop = container.scrollHeight;
}

function removeTypingIndicator() {
    const indicator = document.getElementById("typing-indicator");
    if (indicator) {
        indicator.remove();
    }
}

