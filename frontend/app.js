const result = document.getElementById("result");

// Use relative paths so Nginx can forward requests to the backend.
async function callApi(path) {
  try {
    const response = await fetch(path);
    const data = await response.json();
    result.textContent = data.message ?? data.error ?? `Backend: ${data.status}`;
  } catch {
    result.textContent = "Error: the backend can't be reached.";
  }
}

document.getElementById("health-button").addEventListener("click", () => {
  callApi("/api/health");
});

document.getElementById("hello-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const name = document.getElementById("name").value;
  callApi(`/api/hello?name=${encodeURIComponent(name)}`);
});
