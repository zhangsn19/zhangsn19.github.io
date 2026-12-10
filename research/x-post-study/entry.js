const BACKEND = "https://x-post-rating-study.enjoyablesunbird2.chatgpt.site";

async function startStudy(entryPath, initialize) {
  const status = document.getElementById("connectionStatus");
  const main = document.querySelector("main");
  const url = new URL(entryPath, BACKEND);
  const query = new URLSearchParams(location.search);
  for (const name of ["PROLIFIC_PID", "participant_id", "STUDY_ID", "SESSION_ID", "complete_code", "post_url"]) {
    if (query.has(name)) url.searchParams.set(name, query.get(name));
  }

  async function connect() {
    main.inert = true;
    status.textContent = "Connecting to the study…";
    try {
      const response = await fetch(url, {
        headers: {Accept: "application/json"},
        credentials: "omit",
        cache: "no-store",
        signal: AbortSignal.timeout(20000)
      });
      if (!response.ok) throw new Error("Could not load assignment");
      const context = await response.json();
      if (!/^[A-Za-z0-9_-]{1,64}$/.test(context.complete_code)) throw new Error("Invalid completion code");
      const pid = document.getElementById("pid");
      pid.value = context.prolific_pid || context.participant_id || "";
      if (pid.value) pid.readOnly = true;
      const postLink = document.getElementById("viewPostBtn") || document.getElementById("startStudyBtn");
      if (postLink) {
        postLink.href = context.x_target;
        document.getElementById("loginBtn").href = context.x_login;
      }
      main.inert = false;
      initialize(context);
      status.hidden = true;
    } catch {
      const retry = document.createElement("button");
      retry.type = "button";
      retry.textContent = "Try again";
      retry.addEventListener("click", connect, {once: true});
      status.replaceChildren("The study could not connect. ", retry);
    }
  }
  await connect();
}
