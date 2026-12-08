/* Small silent MP4 teasers: load nearby, decode only while visible. */
(function () {
  "use strict";
  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var states = Array.prototype.map.call(document.querySelectorAll("video.paper-teaser"), function (video) {
    var frame = video.closest(".teaser-frame");
    var button = frame.querySelector(".teaser-toggle");
    var name = button.getAttribute("aria-label").replace(/^Play /, "");
    var state = { video: video, visible: false, userPaused: false, userStarted: false };
    video.muted = true;
    video.defaultMuted = true;
    function updateButton() {
      var playing = !video.paused;
      frame.classList.toggle("is-playing", playing);
      button.textContent = playing ? "Pause" : "Play";
      button.setAttribute("aria-label", (playing ? "Pause " : "Play ") + name);
    }
    button.addEventListener("click", function () {
      if (!video.paused) {
        state.userPaused = true;
        video.pause();
      } else {
        state.userPaused = false;
        state.userStarted = true;
        load(state);
        play(state);
      }
    });
    video.addEventListener("play", updateButton);
    video.addEventListener("pause", updateButton);
    video.addEventListener("playing", function () {
      if (!state.visible || document.hidden || state.userPaused) video.pause();
    });
    video.addEventListener("error", function () {
      // Keep a visible, usable control if a browser cannot autoplay or decode.
      video.controls = true;
      updateButton();
    });
    return state;
  });
  function load(state) {
    if (state.video.hasAttribute("src")) return;
    state.video.preload = "auto";
    state.video.src = state.video.dataset.src;
    state.video.load();
  }
  function play(state) {
    var result = state.video.play();
    if (result && result.catch) result.catch(function () { /* Play button remains available. */ });
  }
  function sync(state) {
    if (state.visible && !document.hidden && !state.userPaused && (!reducedMotion.matches || state.userStarted)) {
      load(state);
      play(state);
    } else {
      state.video.pause();
    }
  }
  if ("IntersectionObserver" in window) {
    var nearby = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var state = states.find(function (s) { return s.video === entry.target; });
        if (!reducedMotion.matches) load(state);
        nearby.unobserve(entry.target);
      });
    }, { rootMargin: "180px 0px" });
    var visible = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var state = states.find(function (s) { return s.video === entry.target; });
        state.visible = entry.isIntersecting && entry.intersectionRatio >= 0.05;
        sync(state);
      });
    }, { threshold: [0, 0.05] });
    states.forEach(function (state) { nearby.observe(state.video); visible.observe(state.video); });
  } else {
    function checkVisible() {
      states.forEach(function (state) {
        var rect = state.video.getBoundingClientRect();
        state.visible = rect.bottom > 0 && rect.top < window.innerHeight;
        sync(state);
      });
    }
    window.addEventListener("scroll", checkVisible, { passive: true });
    window.addEventListener("resize", checkVisible);
    checkVisible();
  }
  document.addEventListener("visibilitychange", function () { states.forEach(sync); });
  if (reducedMotion.addEventListener) reducedMotion.addEventListener("change", function () { states.forEach(sync); });
})();
