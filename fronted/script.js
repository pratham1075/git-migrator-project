document.getElementById("migrateForm").addEventListener("submit", async function(e) {
  e.preventDefault();

  const options = [];
  document.querySelectorAll("input[type=checkbox]:checked")
    .forEach(cb => options.push(cb.value));

  const payload = {
    sourceProvider: document.getElementById("source").value,
    destinationProvider: document.getElementById("destination").value,
    sourceRepo: document.getElementById("sourceRepo").value,
    sourceToken: document.getElementById("sourceToken").value,
    destRepo: document.getElementById("destRepo").value,
    destToken: document.getElementById("destToken").value,
    syncOptions: options
  };

  const res = await fetch("/migrate/manual", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });

  const data = await res.json();
  document.getElementById("output").innerText =
    JSON.stringify(data, null, 2);
});