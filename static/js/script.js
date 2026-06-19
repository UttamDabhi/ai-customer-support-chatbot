document.getElementById("chat-form").addEventListener("submit", async function(e) {
    e.preventDefault();
    let userInput = document.getElementById("user-input").value;
    let chatBox = document.getElementById("chat-box");
    chatBox.innerHTML += "<div><strong>You:</strong> " + userInput + "</div>";
    document.getElementById("user-input").value = "";

    const response = await fetch("/get", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: "msg=" + encodeURIComponent(userInput)
    });
    const data = await response.json();
    chatBox.innerHTML += "<div><strong>Bot:</strong> " + data.response + "</div>";
    chatBox.scrollTop = chatBox.scrollHeight;
});