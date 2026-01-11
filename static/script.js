function sendFeedback(type) {
    fetch("/submit", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({feedback: type})
    });
}

setInterval(() => {
    fetch("/counts")
        .then(res => res.json())
        .then(data => {
            document.getElementById("good").innerText = data.good;
            document.getElementById("average").innerText = data.average;
            document.getElementById("poor").innerText = data.poor;
        });
}, 1000);
