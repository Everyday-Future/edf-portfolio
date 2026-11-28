(function () {
  "use strict";

  /* ---------- Lightbox (project pages) ---------- */
  var box = document.getElementById("lightbox");
  var links = Array.prototype.slice.call(document.querySelectorAll("[data-lightbox]"));
  if (box && links.length) {
    links.sort(function (a, b) { return (+a.dataset.index || 0) - (+b.dataset.index || 0); });
    var img = box.querySelector(".lb-img");
    var stage = box.querySelector(".lb-stage");
    var caption = box.querySelector(".lb-caption");
    var count = box.querySelector(".lb-count");
    var current = 0, lastFocus = null, touchX = null, touchY = null;

    if (links.length < 2) box.classList.add("single");

    function show(i) {
      current = (i + links.length) % links.length;
      var a = links[current];
      box.classList.remove("zoomed");
      img.src = a.getAttribute("href");
      img.alt = a.dataset.caption || (a.querySelector("img") || {}).alt || "";
      caption.textContent = a.dataset.caption || "";
      count.textContent = (current + 1) + " / " + links.length;
      [current + 1, current - 1].forEach(function (n) {
        var pre = new Image();
        pre.src = links[(n + links.length) % links.length].getAttribute("href");
      });
    }
    function open(i) {
      lastFocus = document.activeElement;
      box.hidden = false;
      document.body.classList.add("lb-open");
      show(i);
      box.querySelector(".lb-close").focus();
    }
    function close() {
      box.hidden = true;
      box.classList.remove("zoomed");
      document.body.classList.remove("lb-open");
      if (lastFocus) lastFocus.focus();
    }
    function toggleZoom(e) {
      var zoomed = box.classList.toggle("zoomed");
      if (zoomed && e) {
        var r = img.getBoundingClientRect();
        var fx = (e.clientX - r.left) / r.width, fy = (e.clientY - r.top) / r.height;
        requestAnimationFrame(function () {
          stage.scrollLeft = img.offsetWidth * fx - stage.clientWidth / 2;
          stage.scrollTop = img.offsetHeight * fy - stage.clientHeight / 2;
        });
      }
    }

    links.forEach(function (a, i) {
      a.addEventListener("click", function (e) { e.preventDefault(); open(i); });
    });
    box.querySelector(".lb-close").addEventListener("click", close);
    box.querySelector(".lb-prev").addEventListener("click", function () { show(current - 1); });
    box.querySelector(".lb-next").addEventListener("click", function () { show(current + 1); });
    img.addEventListener("click", toggleZoom);
    stage.addEventListener("click", function (e) { if (e.target === stage && !box.classList.contains("zoomed")) close(); });

    document.addEventListener("keydown", function (e) {
      if (box.hidden) return;
      if (e.key === "Escape") { e.preventDefault(); box.classList.contains("zoomed") ? box.classList.remove("zoomed") : close(); }
      else if (e.key === "ArrowRight") { e.preventDefault(); show(current + 1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); show(current - 1); }
      else if (e.key === "Tab") {
        var f = box.querySelectorAll("button:not([style*='display: none'])");
        var visible = Array.prototype.filter.call(f, function (b) { return b.offsetParent !== null; });
        var first = visible[0], last = visible[visible.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });

    stage.addEventListener("touchstart", function (e) {
      if (e.touches.length !== 1 || box.classList.contains("zoomed")) { touchX = null; return; }
      touchX = e.touches[0].clientX; touchY = e.touches[0].clientY;
    }, { passive: true });
    stage.addEventListener("touchend", function (e) {
      if (touchX === null) return;
      var dx = e.changedTouches[0].clientX - touchX, dy = e.changedTouches[0].clientY - touchY;
      touchX = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) show(current + (dx < 0 ? 1 : -1));
    });
  }

  /* ---------- Contact form ---------- */
  Array.prototype.forEach.call(document.querySelectorAll(".contact-form"), function (form) {
    var status = form.querySelector(".form-status");
    form.addEventListener("submit", function (e) {
      var data = new FormData(form);
      if (data.get("_gotcha")) { e.preventDefault(); return; }
      var mailto = form.dataset.mailto;
      if (mailto) {
        e.preventDefault();
        var subject = "Project inquiry: " + (data.get("project_type") || "") + " — " + (data.get("name") || "");
        var body = data.get("message") + "\n\n" + data.get("name") + "\n" + data.get("email");
        window.location.href = "mailto:" + mailto + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
        return;
      }
      if (!window.fetch) return; // without fetch the form posts normally and Formspree shows its own page
      e.preventDefault();
      var btn = form.querySelector("button[type=submit]");
      Array.prototype.forEach.call(form.querySelectorAll("[aria-invalid]"), function (f) { f.removeAttribute("aria-invalid"); });
      btn.disabled = true;
      status.className = "form-status";
      status.textContent = "Sending…";
      fetch(form.action, { method: "POST", body: data, headers: { Accept: "application/json" } })
        .then(function (r) {
          return r.json().catch(function () { return {}; }).then(function (body) {
            if (r.ok) {
              form.reset();
              status.className = "form-status ok";
              status.textContent = "Thanks — your message is on its way. We’ll be in touch.";
              return;
            }
            var errs = (body && body.errors) || [];
            errs.forEach(function (er) {
              var f = er.field && form.querySelector("[name='" + er.field + "']");
              if (f) f.setAttribute("aria-invalid", "true");
            });
            var msg = errs.map(function (er) { return er.message; }).filter(Boolean).join(" ");
            status.className = "form-status err";
            status.textContent = msg || "Something went wrong sending your message.";
          });
        })
        .catch(function () {
          status.className = "form-status err";
          status.textContent = "Couldn’t reach the server. Please email us directly.";
        })
        .then(function () { btn.disabled = false; });
    });
  });
})();
