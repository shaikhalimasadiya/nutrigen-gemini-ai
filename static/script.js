async function send() {
  const input = document.getElementById("input").value;

  const response = await fetch("/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: input }),
  });

  const data = await response.json();
  document.getElementById("output").innerText = data.reply;
}
