(() => {
  const base = "https://api.churchlivepro.com/api/v1/app/support";
  const tokenKey = "onemouse.support.token";
  const prefix = "[OneMouse] ";
  const lang = document.documentElement.lang;
  const words = lang === "ko" ? {
    you: "나", team: "고객 지원", closed: "상담이 종료되었습니다. 새 문의를 남길 수 있습니다.",
    readError: "답변을 불러오지 못했습니다. 다시 연결하고 있습니다.",
    sendError: "전송을 확인할 수 없습니다. 대화 내용을 확인한 후 다시 시도해 주세요.",
    sending: "보내는 중…"
  } : {
    you: "You", team: "Support", closed: "This conversation is closed. You can send a new inquiry.",
    readError: "Couldn’t load replies. Reconnecting…",
    sendError: "Delivery could not be confirmed. Check the conversation before trying again.",
    sending: "Sending…"
  };
  const element = name => document.getElementById("support-" + name);
  const open = element("open"), panel = element("panel"), input = element("input");
  const send = element("send"), status = element("status"), log = element("log");
  let token = "";
  try { token = localStorage.getItem(tokenKey) || ""; } catch {}
  let historyLoaded = false, closed = false, sending = false, reading = false;
  let lastAdminId = 0, revision = 0, timer;

  function saveToken(value) {
    token = value;
    try {
      if (value) localStorage.setItem(tokenKey, value);
      else localStorage.removeItem(tokenKey);
    } catch {}
  }

  async function request(path, body) {
    const headers = {};
    if (token) headers["X-Support-Token"] = token;
    const options = { headers, cache: "no-store", credentials: "omit", signal: AbortSignal.timeout(15000) };
    if (body) {
      headers["Content-Type"] = "application/json";
      options.method = "POST";
      options.body = JSON.stringify(body);
    }
    const response = await fetch(base + path, options);
    const data = await response.json();
    if (!response.ok) throw Object.assign(new Error(), { status: response.status, closed: data.closed });
    return data;
  }

  function append(sender, content) {
    if (typeof content !== "string") return;
    const mine = sender === "user";
    const entry = document.createElement("p");
    if (mine) entry.className = "outgoing";
    const body = mine && content.startsWith(prefix) ? content.slice(prefix.length) : content;
    entry.textContent = body;
    entry.setAttribute("aria-label", (mine ? words.you : words.team) + ": " + body);
    log.append(entry);
    log.scrollTop = log.scrollHeight;
  }

  function updateForm() {
    send.disabled = sending || !input.value.trim() || (!!token && !historyLoaded && !closed);
  }

  function schedule(delay = 5000) {
    clearTimeout(timer);
    if (!panel.hidden && token && !closed) timer = setTimeout(refresh, delay);
  }

  async function refresh() {
    if (reading || sending || closed || !token || panel.hidden) return;
    reading = true;
    const startRevision = revision;
    let delay = 5000;
    try {
      const history = !historyLoaded;
      const data = await request(history ? "/history" : "/poll?since_id=" + lastAdminId);
      if (revision !== startRevision) return;
      if (history) {
        log.replaceChildren();
        lastAdminId = 0;
      }
      for (const message of data.messages) {
        const sender = history ? message.sender : "admin";
        if (sender === "admin") {
          if (!history && message.id <= lastAdminId) continue;
          lastAdminId = Math.max(lastAdminId, Number(message.id));
        }
        append(sender, message.content);
      }
      historyLoaded = true;
      closed = data.session_status === "closed" || data.session_status === "none";
      if (closed) status.textContent = words.closed;
      else if (status.textContent === words.readError) status.textContent = "";
    } catch (error) {
      if (revision !== startRevision) return;
      if (error.status === 401 || error.status === 404) {
        saveToken("");
        closed = true;
        status.textContent = words.closed;
      } else {
        status.textContent = words.readError;
        delay = 15000;
      }
    } finally {
      reading = false;
      updateForm();
      schedule(delay);
    }
  }

  function show(visible) {
    panel.hidden = !visible;
    open.hidden = visible;
    open.setAttribute("aria-expanded", String(visible));
    if (visible) {
      input.focus();
      refresh();
    } else {
      clearTimeout(timer);
      open.focus();
    }
  }

  open.hidden = false;
  open.addEventListener("click", () => show(true));
  element("close").addEventListener("click", () => show(false));
  panel.addEventListener("keydown", event => {
    if (event.key === "Escape" && !event.isComposing) show(false);
  });
  input.addEventListener("input", updateForm);
  element("form").addEventListener("submit", async event => {
    event.preventDefault();
    if (send.disabled) return;
    clearTimeout(timer);
    revision++;
    sending = true;
    input.readOnly = true;
    if (document.activeElement === send) input.focus();
    updateForm();
    const content = prefix + input.value.trim();
    status.textContent = words.sending;
    try {
      if (closed) saveToken("");
      const data = await request("/send", { content, lang });
      if (data.token) saveToken(data.token);
      if (!token) throw new Error();
      if (closed || data.is_new_session) {
        log.replaceChildren();
        lastAdminId = 0;
      }
      closed = false;
      historyLoaded = true;
      append("user", content);
      input.value = "";
      status.textContent = "";
    } catch (error) {
      if (error.closed) closed = true;
      historyLoaded = false;
      status.textContent = closed ? words.closed : words.sendError;
    } finally {
      sending = false;
      input.readOnly = false;
      updateForm();
      schedule();
    }
  });
})();
