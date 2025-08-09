async function sendPrompt() {
    let prompt = document.getElementById("prompt").value;
    let responseDiv = document.getElementById("response");
    responseDiv.innerHTML = "Thinking...";

    try {
        let res = await fetch("/chat", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({prompt: prompt})
        });
        let data = await res.json();
        if (data.response) {
            responseDiv.innerHTML = data.response;
        } else {
            responseDiv.innerHTML = "Error: " + data.error;
        }
    } catch (err) {
        responseDiv.innerHTML = "Error: " + err.message;
    }
}
