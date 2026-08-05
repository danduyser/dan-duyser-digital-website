/* Dan Duyser Digital — site behaviour.
   Nothing here is required for the content to be readable; every feature
   degrades to a working static page if JS fails. */
(function () {
  "use strict";

  /* There's no mobile menu anymore — the header shows just the logo and a
     compact "Let's talk" CTA below the desktop breakpoint (CSS hides the
     nav links, no drawer/toggle to wire up), so there's nothing to do here. */

  /* ---------- approach page: highlight the cube face for the phase in view ---------- */
  var cube = document.querySelector(".cube");
  var phases = document.querySelectorAll("[data-phase]");

  if (cube && phases.length && "IntersectionObserver" in window) {
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!reduce) {
      var setFace = function (name) {
        cube.classList.remove("is-discover", "is-define", "is-deliver");
        if (name) { cube.classList.add("is-" + name); }
      };

      var observer = new IntersectionObserver(function (entries) {
        // Pick the entry nearest the top of the viewport that is intersecting.
        var best = null;
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) { return; }
          if (!best || entry.boundingClientRect.top < best.boundingClientRect.top) {
            best = entry;
          }
        });
        if (best) { setFace(best.target.getAttribute("data-phase")); }
      }, { rootMargin: "-45% 0px -45% 0px", threshold: 0 });

      Array.prototype.forEach.call(phases, function (el) { observer.observe(el); });
    }
  }

  /* ---------- contact form ---------- */
  var form = document.querySelector("[data-validate]");
  if (!form) { return; }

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
