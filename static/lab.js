(() => {
  const button = document.getElementById("run-python");
  if (!button) return;
  let interpreter;
  button.addEventListener("click", async () => {
    const status = document.getElementById("lab-status");
    const output = document.getElementById("lab-output");
    button.disabled = true;
    status.textContent = interpreter ? "Running…" : "Loading Python runtime…";
    output.textContent = "";
    try {
      if (!interpreter) {
        const mod = await import("https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.mjs");
        interpreter = await mod.loadPyodide();
      }
      const lines = [];
      interpreter.setStdout({batched: value => lines.push(value)});
      interpreter.setStderr({batched: value => lines.push(value)});
      await interpreter.runPythonAsync(document.getElementById("python-code").value);
      output.textContent = lines.join("\n") || "(No output. Try print(...).)";
      status.textContent = "Python is ready";
    } catch (error) {
      output.textContent = String(error).replace(/^PythonError: /, "");
      status.textContent = "Could not load Python. Check your connection.";
    } finally {
      button.disabled = false;
    }
  });
})();
