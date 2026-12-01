const $ = id => document.getElementById(id);
$("analyze").addEventListener("click", async () => {
  const button = $("analyze"), status = $("status");
  button.disabled = true; status.textContent = "Analyzing…";
  const tests = $("runTests").checked ? [{input: $("testInput").value, expected_output: $("expected").value}] : [];
  const payload = {code: $("code").value, hypotheses: $("hypotheses").value.split("\n").filter(Boolean), tests, run_tests: $("runTests").checked, language:"python"};
  try {
    const response = await fetch("/analyze", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload)});
    if (!response.ok) throw new Error((await response.text()).slice(0,500));
    render(await response.json()); status.textContent = "Complete";
  } catch (e) { status.textContent = "Error: " + e.message; }
  finally { button.disabled = false; }
});
function render(data) {
  $("results").classList.remove("hidden");
  const f = data.reasoning_fault;
  let html = `<div class="result-card"><span class="pill">${esc(f.category)}</span><p>${esc(f.explanation)}</p><b>Baseline confidence:</b> ${Math.round(f.confidence*100)}%<p><b>Evidence</b></p><ul>${f.evidence.map(x=>`<li>${esc(x)}</li>`).join("") || "<li>No explicit evidence extracted</li>"}</ul></div>`;
  html += `<h3>Test results</h3>`;
  html += data.test_results.length ? data.test_results.map(t=>`<div class="result-card"><b>Test ${t.index}: ${esc(t.status)}</b><p>Expected: ${esc(t.expected_output ?? "—")}<br>Actual: ${esc(t.actual_output ?? "—")}</p>${t.stderr?`<pre>${esc(t.stderr)}</pre>`:""}</div>`).join("") : "<p>Tests were not run.</p>";
  html += `<h3>Suspect lines</h3>`;
  html += data.suspect_lines.length ? `<ul>${data.suspect_lines.map(s=>`<li><b>Line ${s.line}</b> · ${esc(s.source)} · ${Math.round(s.confidence*100)}%<br>${esc(s.reason)}</li>`).join("")}</ul>` : "<p>No AST candidates found.</p>";
  html += `<h3>Suggested next steps</h3><ul>${data.suggestions.map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`;
  html += `<details><summary>Limitations</summary><ul>${data.limitations.map(x=>`<li>${esc(x)}</li>`).join("")}</ul></details>`;
  $("report").innerHTML = html;
}
function esc(v){return String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
