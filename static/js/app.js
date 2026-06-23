let sessionId = crypto.randomUUID();

async function sendMessage() {

    const input = document.getElementById("userInput");
    const chatBox = document.getElementById("chatBox");
    const safetyToggle = document.getElementById("safetyToggle");

    const message = input.value;
    if (!message) return;

    // Display user message
    chatBox.innerHTML += `<div class="user-msg"><b>You:</b> ${message}</div>`;

    input.value = "";

    // Show loading
    chatBox.innerHTML += `<div class="bot-msg"><i>Thinking...</i></div>`;

    const response = await fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            session_id: sessionId,
            message: message,
            safety_enabled: safetyToggle.checked
        })
    });

    const data = await response.json();

    // Remove loading text
    chatBox.innerHTML = chatBox.innerHTML.replace('<div class="bot-msg"><i>Thinking...</i></div>', '');

    // Show response
    chatBox.innerHTML += `<div class="bot-msg"><b>AI:</b> ${data.response}</div>`;

    chatBox.scrollTop = chatBox.scrollHeight;
}