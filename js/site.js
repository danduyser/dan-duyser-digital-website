/* Dan Duyser Digital — site behaviour.
   Nothing here is required for the content to be readable; every feature
   degrades to a working static page if JS fails. */
(function () {
  "use strict";

  /* Keep the copyright current even between static site builds. */
  document.querySelectorAll("[data-current-year]").forEach(function (year) {
    year.textContent = String(new Date().getFullYear());
  });

  /* Responsive menu: an ordinary visible nav when JS is unavailable. */
  var menu = document.querySelector(".menu-toggle");
  var nav = document.getElementById("site-nav");
  if (menu && nav) {
    var mobile = window.matchMedia("(max-width: 820px)");
    function setOpen(open) {
      menu.setAttribute("aria-expanded", String(open));
      menu.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      nav.hidden = mobile.matches && !open;
    }
    function syncMenu() { menu.hidden = !mobile.matches; setOpen(false); }
    menu.addEventListener("click", function () { setOpen(menu.getAttribute("aria-expanded") !== "true"); });
    nav.addEventListener("click", function (event) {
      if (event.target.closest("a") && mobile.matches) setOpen(false);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
        setOpen(false); menu.focus();
      }
    });
    if (mobile.addEventListener) mobile.addEventListener("change", syncMenu);
    else mobile.addListener(syncMenu);
    syncMenu();
  }

  /* Before/after comparison. Both screenshots remain readable without JS. */
  document.querySelectorAll("[data-comparison]").forEach(function (comparison) {
    var toggle = comparison.querySelector("[data-comparison-toggle]");
    var panels = comparison.querySelectorAll("[data-comparison-panel]");
    if (!toggle || panels.length !== 2) { return; }
    function show(state) {
      toggle.setAttribute("aria-checked", String(state === "after"));
      panels.forEach(function (panel) {
        panel.hidden = panel.dataset.comparisonPanel !== state;
      });
    }
    toggle.addEventListener("click", function () {
      show(toggle.getAttribute("aria-checked") === "true" ? "before" : "after");
    });
    show("after");
    comparison.classList.add("is-enhanced");
    toggle.hidden = false;
  });

  /* ArtisLux's actual native-range lighting comparison. */
  document.querySelectorAll("[data-case-ba]").forEach(function (ba) {
    var range = ba.querySelector(".case-ba__range");
    if (!range) return;
    function setSplit() {
      var n=Number(range.value);
      ba.style.setProperty("--split", n+"%");
      range.setAttribute("aria-valuetext", n+"% before, "+(100-n)+"% after");
    }
    function touched() { ba.classList.add("is-touched"); }
    range.addEventListener("input",function () { setSplit(); touched(); });
    range.addEventListener("pointerdown",touched);
    range.addEventListener("focus",touched);
    ba.classList.add("is-enhanced");
    ba.querySelector(".case-ba__handle").hidden=false;
    ba.querySelector(".case-ba__hint").hidden=false;
    range.hidden=false;
    setSplit();
  });

  /* Case study callouts: one anchored, dismissible note at a time. All notes
     remain available in the expanded disclosure when JS is unavailable. */
  var activeNote = null;
  function closeNote(restoreFocus) {
    if (!activeNote) { return; }
    var previous = activeNote;
    activeNote = null;
    previous.panel.hidden = true;
    previous.marker.setAttribute("aria-expanded", "false");
    if (restoreFocus) { previous.marker.focus({preventScroll:true}); }
  }
  function placeNote() {
    if (!activeNote) { return; }
    var marker = activeNote.marker.getBoundingClientRect();
    var panel = activeNote.panel;
    var margin = 12, gap = 6;
    var w = document.documentElement.clientWidth;
    var h = document.documentElement.clientHeight;
    // Prefer below the marker; flip above if the viewport has more space.
    var x = Math.min(Math.max(marker.left + marker.width/2 - panel.offsetWidth/2,margin),w-panel.offsetWidth-margin);
    var below = marker.bottom+gap;
    var above = marker.top-gap-panel.offsetHeight;
    var y = below+panel.offsetHeight <= h-margin ? below :
      (above >= margin ? above : Math.max(margin,h-panel.offsetHeight-margin));
    panel.style.left = Math.max(margin,x)+"px";
    panel.style.top = y+"px";
  }
  document.querySelectorAll("[data-case-chapter]").forEach(function (chapter) {
    var markers = chapter.querySelectorAll("[data-case-marker]");
    var panel = chapter.querySelector("[data-case-popover]");
    var disclosure = chapter.querySelector("[data-case-notes]");
    if (!markers.length || !panel || !disclosure) { return; }
    chapter.classList.add("is-enhanced");
    disclosure.open = false;
    markers.forEach(function (marker) {
      marker.hidden = false;
      marker.addEventListener("click",function () {
        if (activeNote && activeNote.marker === marker) { closeNote(true); return; }
        closeNote(false);
        var note = document.getElementById(chapter.getAttribute("aria-labelledby")+"-note-"+marker.dataset.caseMarker);
        if (!note) { return; }
        panel.querySelector("[data-case-popover-title]").textContent = note.querySelector("strong").textContent;
        panel.querySelector("[data-case-popover-copy]").textContent = note.querySelector("p").textContent;
        activeNote = {marker:marker,panel:panel};
        marker.setAttribute("aria-expanded","true");
        panel.hidden = false;
        placeNote();
        panel.focus({preventScroll:true});
      });
    });
    panel.querySelector("[data-case-close]").addEventListener("click",function () { closeNote(true); });
  });
  if (document.querySelector("[data-case-chapter].is-enhanced")) {
    document.querySelectorAll("[data-case-hint]").forEach(function (hint) { hint.hidden = false; });
    document.addEventListener("click",function (e) {
      if (activeNote && !activeNote.panel.contains(e.target) && !activeNote.marker.contains(e.target)) {
        closeNote(false);
      }
    });
    document.addEventListener("keydown",function (e) {
      if (e.key === "Escape" && activeNote) { closeNote(true); }
    });
    // Keep the note attached while the marker is visible. Dismiss once it
    // scrolls off screen instead of leaving a floating orphan on the page.
    window.addEventListener("scroll",function () {
      if (!activeNote) { return; }
      var rect=activeNote.marker.getBoundingClientRect();
      if (rect.bottom < 0 || rect.top > document.documentElement.clientHeight) { closeNote(false); }
      else { placeNote(); }
    },{passive:true});
    window.addEventListener("resize",placeNote);
  }

  /* ---------- contact form ---------- */
  var form = document.querySelector("[data-validate]");
  if (!form) { return; }

  form.noValidate = true;
  var status = form.querySelector(".form-status");

  var showError = function (input, message) {
    var field = input.closest(".field");
    if (!field) { return; }
    field.classList.add("has-error");
    var box = field.querySelector(".error");
    if (box) { box.textContent = message; }
    input.setAttribute("aria-invalid", "true");
  };

  var clearError = function (input) {
    var field = input.closest(".field");
    if (!field) { return; }
    field.classList.remove("has-error");
    input.removeAttribute("aria-invalid");
  };

  var looksLikeEmail = function (value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value.trim());
  };

  // A URL field people will type "acme.com" into. Accept that.
  var looksLikeUrl = function (value) {
    var v = value.trim();
    if (!v) { return false; }
    if (/^(none|n\/a|no site|don't have one|dont have one)$/i.test(v)) { return true; }
    return /^(https?:\/\/)?[^\s.]+\.[^\s]{2,}$/.test(v);
  };

  form.addEventListener("submit", function (e) {
    var problems = [];

    var name = form.querySelector("#name");
    var email = form.querySelector("#email");
    var site = form.querySelector("#website");

    [name, email, site].forEach(function (input) { if (input) { clearError(input); } });

    if (name && !name.value.trim()) {
      showError(name, "Please add your name.");
      problems.push(name);
    }
    if (email && !looksLikeEmail(email.value)) {
      showError(email, "Please check this email address — I'll reply to it.");
      problems.push(email);
    }
    // The website field is required on some forms and optional on others
    // (the homepage dropped the requirement). Only enforce presence when
    // the field is actually marked required; if something was typed in
    // either case, still check it looks like a real address.
    if (site) {
      var siteValue = site.value.trim();
      if (site.hasAttribute("required") && !siteValue) {
        showError(site, "Add your web address, or write \u201cnone\u201d if there isn't one yet.");
        problems.push(site);
      } else if (siteValue && !looksLikeUrl(siteValue)) {
        showError(site, "Add your web address, or write \u201cnone\u201d if there isn't one yet.");
        problems.push(site);
      }
    }

    if (problems.length) {
      e.preventDefault();
      if (status) {
        status.textContent =
          problems.length === 1
            ? "One field needs a look before this can send."
            : problems.length + " fields need a look before this can send.";
      }
      problems[0].focus();
      return;
    }

    // Belt-and-suspenders duplicate-submit guard: the disabled button below
    // is what actually stops a second click/Enter, this just short-circuits
    // anything that slips through before the button's disabled state paints.
    if (form.dataset.submitting === "true") {
      e.preventDefault();
      return;
    }

    var submitBtn = form.querySelector("button[type=submit]");
    var sendingLabel = "Sending\u2026";
    var originalLabel = submitBtn ? submitBtn.textContent : "";

    // ---------- state 1: submitting ----------
    // Disable the button and relabel it so a second click can't fire a
    // second submission, and leave every field exactly as typed \u2014 nothing
    // gets cleared until we know whether this succeeded.
    form.dataset.submitting = "true";
    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = sendingLabel;
    }
    if (status) { status.textContent = sendingLabel; }

    // There's no dedicated "thanks" page \u2014 the form lives inline on the
    // page it's on, so on success we swap in a confirmation message instead
    // of letting Netlify redirect to its own generic success page. Without
    // fetch, the native submit proceeds and Netlify's default success page
    // takes over, which still works, just as a full-page redirect instead
    // (and there's no button state to restore, since the page is leaving).
    if (!window.fetch) { return; }

    e.preventDefault();
    var data = new FormData(form);

    var restoreButton = function () {
      form.dataset.submitting = "false";
      if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.textContent = originalLabel;
      }
    };

    // ---------- state 3: error (defined first, used by both failure paths) ----------
    // Nothing in the form is touched \u2014 every field the person typed is
    // still sitting right there under this message.
    var showSubmitError = function () {
      restoreButton();
      if (status) {
        status.textContent =
          "Something went wrong, and your message wasn\u2019t sent. Please try again. Your information has been kept below.";
      }
    };

    // Netlify Forms: POST url-encoded body to "/", not JSON, and not to the
    // form's own action \u2014 that's how a static HTML form with
    // data-netlify="true" gets routed to Netlify's form-handling backend
    // instead of actually loading whatever "/" renders. The honeypot field
    // (name="bot-field", matching the form's netlify-honeypot attribute) is
    // a normal field inside the form, so FormData/URLSearchParams already
    // carries it in the body here without any extra step.
    // docs.netlify.com/manage/forms/setup/#submit-html-forms-with-ajax
    // docs.netlify.com/manage/forms/spam-filters/#honeypot-field
    fetch("/", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams(data).toString()
    }).then(function (res) {
      if (res.ok) {
        // ---------- state 2: success ----------
        var success = document.createElement("div");
        success.className = "form-success";
        success.setAttribute("role", "status");
        success.setAttribute("aria-live", "polite");
        success.setAttribute("tabindex", "-1");
        success.innerHTML =
          "<h3>Thanks\u2014your message is on its way.</h3>" +
          "<p>I\u2019ll usually reply within two business days.</p>";
        form.replaceWith(success);
        success.focus();
      } else {
        showSubmitError();
      }
    }).catch(function () {
      showSubmitError();
    });
  });

  // Clear an error as soon as the person starts fixing it.
  Array.prototype.forEach.call(form.querySelectorAll("input, textarea"), function (input) {
    input.addEventListener("input", function () {
      if (input.closest(".field") && input.closest(".field").classList.contains("has-error")) {
        clearError(input);
        if (status) { status.textContent = ""; }
      }
    });
  });
})();
