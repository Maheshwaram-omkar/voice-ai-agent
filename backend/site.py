from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
def homepage():
    return """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Voice AI Agent</title>
  <style>
    :root {
      --ink: #1c2430;
      --muted: #637083;
      --line: #dbe1eb;
      --accent: #ff6a3d;
      --accent-dark: #db4f26;
      --bot: #f2f8ff;
      --user: #14213d;
      --surface: #ffffff;
    }
    * { box-sizing: border-box; }
    html, body { height: 100%; }
    body {
      margin: 0;
      font-family: "Segoe UI", "Trebuchet MS", sans-serif;
      color: var(--ink);
      background:
        radial-gradient(1300px 540px at -20% -20%, #ffd9cf 0%, transparent 60%),
        radial-gradient(1000px 500px at 110% -10%, #dcecff 0%, transparent 60%),
        linear-gradient(180deg, #f7f9fd 0%, #eff4fb 100%);
      display: grid;
      place-items: center;
      padding: 16px;
    }
    .app {
      width: min(980px, 100%);
      height: min(90vh, 860px);
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 20px;
      box-shadow: 0 24px 40px rgba(25, 39, 62, 0.12);
      display: grid;
      grid-template-rows: auto 1fr auto;
      overflow: hidden;
      animation: pop 420ms ease;
    }
    @keyframes pop {
      from { opacity: 0; transform: translateY(10px) scale(0.99); }
      to { opacity: 1; transform: translateY(0) scale(1); }
    }
    .head {
      padding: 18px 20px;
      border-bottom: 1px solid var(--line);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      background: linear-gradient(90deg, #fff5f1, #f4f8ff);
    }
    .title {
      margin: 0;
      font-size: clamp(1.05rem, 2.6vw, 1.35rem);
      letter-spacing: 0.2px;
    }
    .sub {
      margin: 4px 0 0;
      font-size: 0.88rem;
      color: var(--muted);
    }
    .state {
      font-size: 0.82rem;
      color: var(--muted);
      border: 1px solid var(--line);
      border-radius: 999px;
      padding: 6px 10px;
      background: #fff;
      white-space: nowrap;
      transition: all 200ms ease;
    }
    .state.busy {
      border-color: #ffcfbe;
      color: var(--accent-dark);
      background: #fff4ef;
    }
    .chat {
      overflow-y: auto;
      padding: 18px 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      scroll-behavior: smooth;
    }
    .bubble {
      max-width: min(75ch, 88%);
      border-radius: 16px;
      padding: 12px 14px;
      line-height: 1.45;
      font-size: 0.95rem;
      white-space: pre-wrap;
      word-break: break-word;
      opacity: 0;
      transform: translateY(8px);
      animation: slideIn 260ms ease forwards;
    }
    @keyframes slideIn {
      to { opacity: 1; transform: translateY(0); }
    }
    .bubble.user {
      margin-left: auto;
      background: var(--user);
      color: #fff;
      border-bottom-right-radius: 6px;
    }
    .bubble.bot {
      margin-right: auto;
      background: var(--bot);
      color: #0f1c2f;
      border: 1px solid #d3e6ff;
      border-bottom-left-radius: 6px;
    }
    .meta {
      margin-top: 6px;
      font-size: 0.75rem;
      color: var(--muted);
      opacity: 0.9;
    }
    .typing {
      display: inline-flex;
      gap: 4px;
      align-items: center;
    }
    .typing i {
      width: 6px;
      height: 6px;
      border-radius: 99px;
      background: #7182a0;
      animation: blink 900ms infinite ease-in-out;
    }
    .typing i:nth-child(2) { animation-delay: 150ms; }
    .typing i:nth-child(3) { animation-delay: 300ms; }
    @keyframes blink {
      0%, 80%, 100% { transform: scale(0.7); opacity: 0.5; }
      40% { transform: scale(1); opacity: 1; }
    }
    .composer {
      border-top: 1px solid var(--line);
      padding: 12px;
      background: #fbfdff;
    }
    .input-wrap {
      display: grid;
      grid-template-columns: 1fr auto;
      gap: 8px;
      align-items: end;
    }
    textarea {
      width: 100%;
      min-height: 52px;
      max-height: 140px;
      resize: none;
      border: 1px solid #bec8d8;
      border-radius: 14px;
      padding: 12px;
      font: inherit;
      line-height: 1.4;
      outline: none;
      background: #fff;
      transition: box-shadow 160ms ease, border-color 160ms ease;
    }
    textarea:focus {
      border-color: #ff976f;
      box-shadow: 0 0 0 4px rgba(255, 106, 61, 0.14);
    }
    button {
      border: 0;
      border-radius: 12px;
      padding: 12px 15px;
      background: linear-gradient(90deg, var(--accent), #ff8f47);
      color: #fff;
      font-weight: 700;
      cursor: pointer;
      transition: transform 120ms ease, filter 120ms ease, opacity 120ms ease;
    }
    button:hover { filter: brightness(1.04); }
    button:active { transform: translateY(1px); }
    button:disabled { opacity: 0.7; cursor: wait; }
    .hint {
      margin-top: 8px;
      color: var(--muted);
      font-size: 0.8rem;
      padding-left: 4px;
    }
    @media (max-width: 680px) {
      .app { height: 92vh; border-radius: 16px; }
      .head { padding: 14px; }
      .bubble { max-width: 94%; }
      .composer { padding: 10px; }
    }
  </style>
</head>
<body>
  <main class="app">
    <header class="head">
      <div>
        <h1 class="title">Voice AI Agent Console</h1>
        <p class="sub">Smooth text simulation over your live /debug backend endpoint.</p>
      </div>
      <div id="status" class="state">Ready</div>
    </header>

    <section id="chat" class="chat">
      <article class="bubble bot">
        Welcome. Ask to book or cancel appointments.
        <div class="meta">System</div>
      </article>
    </section>

    <footer class="composer">
      <div class="input-wrap">
        <textarea id="prompt" placeholder="Book an appointment with Dr Rao tomorrow at 10 AM"></textarea>
        <button id="sendBtn" type="button">Send</button>
      </div>
      <div class="hint">Press Ctrl+Enter to send</div>
    </footer>
  </main>

  <script>
    const promptEl = document.getElementById("prompt");
    const sendBtn = document.getElementById("sendBtn");
    const statusEl = document.getElementById("status");
    const chatEl = document.getElementById("chat");

    function autoResize() {
      promptEl.style.height = "0px";
      promptEl.style.height = Math.min(promptEl.scrollHeight, 140) + "px";
    }

    function appendBubble(text, kind, metaText) {
      const card = document.createElement("article");
      card.className = "bubble " + kind;
      card.textContent = text;
      const meta = document.createElement("div");
      meta.className = "meta";
      meta.textContent = metaText;
      card.appendChild(meta);
      chatEl.appendChild(card);
      chatEl.scrollTop = chatEl.scrollHeight;
      return card;
    }

    function appendTyping() {
      const card = document.createElement("article");
      card.className = "bubble bot";
      card.innerHTML = '<span class="typing"><i></i><i></i><i></i></span><div class="meta">Assistant is typing...</div>';
      chatEl.appendChild(card);
      chatEl.scrollTop = chatEl.scrollHeight;
      return card;
    }

    async function sendPrompt() {
      const text = promptEl.value.trim();
      if (!text) return;

      appendBubble(text, "user", "You");
      promptEl.value = "";
      autoResize();
      sendBtn.disabled = true;
      statusEl.textContent = "Processing";
      statusEl.classList.add("busy");

      const typingNode = appendTyping();

      try {
        const res = await fetch("/debug", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ text: text })
        });
        if (!res.ok) {
          const raw = await res.text();
          throw new Error("HTTP " + res.status + " " + raw);
        }
        const data = await res.json();
        typingNode.remove();
        appendBubble(data.response_text + "\\n\\nLanguage: " + data.language, "bot", "Assistant");
        statusEl.textContent = "Done";
      } catch (err) {
        typingNode.remove();
        appendBubble("Request failed: " + err.message, "bot", "Error");
        statusEl.textContent = "Error";
      } finally {
        sendBtn.disabled = false;
        statusEl.classList.remove("busy");
      }
    }

    sendBtn.addEventListener("click", sendPrompt);
    promptEl.addEventListener("input", autoResize);
    promptEl.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        sendPrompt();
      }
    });
    autoResize();
  </script>
</body>
</html>
"""
