function sendMessage() {

    let userInput = document.getElementById("userInput");
    let message = userInput.value;

    if (message.trim() === "") return;

    let chatbox = document.getElementById("chatbox");

    // User Message
    chatbox.innerHTML += `
        <div class="user-message">
            <b>You:</b> ${message}
        </div>
    `;

    fetch("/get", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: "msg=" + message
    })
    .then(response => response.json())
    .then(data => {

        // Bot Message
        chatbox.innerHTML += `
            <div class="bot-message">
                <b>Bot:</b> ${data.reply}
            </div>
        `;

        chatbox.scrollTop = chatbox.scrollHeight;
    });

    userInput.value = "";
}