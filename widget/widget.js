// Embeddable AI receptionist widget (demo).
// Usage: <script src="widget.js" data-api="http://localhost:8000"></script>
(function () {
  const api = document.currentScript.dataset.api || "http://localhost:8000";
  let state = {};
  const box = document.createElement("div");
  box.style.cssText = "position:fixed;right:16px;bottom:16px;width:340px;max-width:92vw;" +
    "font-family:system-ui,sans-serif;z-index:9999";
  box.innerHTML =
    '<div id="air-panel" style="display:none;background:#fff;border:1px solid #ddd;' +
    'border-radius:16px;overflow:hidden;box-shadow:0 12px 40px rgba(0,0,0,.18)">' +
    '<div style="background:#0f766e;color:#fff;padding:14px 16px;font-weight:600">' +
    'Brightpath Dental (Demo)<div style="font-weight:400;font-size:12px;opacity:.85">' +
    'Fictional practice - AI receptionist demo</div></div>' +
    '<div id="air-msgs" style="height:320px;overflow:auto;padding:12px;background:#f8fafc"></div>' +
    '<div style="display:flex;gap:8px;padding:10px;border-top:1px solid #e5e7eb">' +
    '<input id="air-in" placeholder="Ask or book a visit..." style="flex:1;padding:10px;' +
    'border:1px solid #d1d5db;border-radius:10px">' +
    '<button id="air-send" style="background:#0f766e;color:#fff;border:0;padding:10px 14px;' +
    'border-radius:10px;cursor:pointer">Send</button></div></div>' +
    '<button id="air-btn" style="float:right;margin-top:10px;background:#0f766e;color:#fff;' +
    'border:0;padding:13px 18px;border-radius:999px;cursor:pointer;font-weight:600;' +
    'box-shadow:0 8px 24px rgba(0,0,0,.2)">Chat with us</button>';
  document.body.appendChild(box);
  const panel = box.querySelector("#air-panel"), msgs = box.querySelector("#air-msgs"),
        input = box.querySelector("#air-in");
  function add(text, me) {
    const d = document.createElement("div");
    d.textContent = text;
    d.style.cssText = "max-width:85%;padding:9px 12px;border-radius:14px;margin:6px 0;" +
      "font-size:14px;line-height:1.45;" + (me
        ? "background:#0f766e;color:#fff;margin-left:auto"
        : "background:#fff;border:1px solid #e5e7eb");
    msgs.appendChild(d); msgs.scrollTop = msgs.scrollHeight;
  }
  async function send(text) {
    add(text, true);
    try {
      const r = await fetch(api + "/chat", { method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text, state }) });
      const j = await r.json(); state = j.state || {}; add(j.reply, false);
    } catch (e) { add("Demo backend offline - start it with uvicorn (see README).", false); }
  }
  box.querySelector("#air-btn").onclick = () => {
    const open = panel.style.display !== "none";
    panel.style.display = open ? "none" : "block";
    if (!open && !msgs.children.length)
      add("Hi! I'm the demo AI receptionist for Brightpath Dental (fictional). Ask about hours, insurance, or book a visit.", false);
  };
  box.querySelector("#air-send").onclick = () => {
    const v = input.value.trim(); if (v) { input.value = ""; send(v); }
  };
  input.addEventListener("keydown", e => { if (e.key === "Enter") box.querySelector("#air-send").click(); });
})();
