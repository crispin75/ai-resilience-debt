document$.subscribe(() => {
  document.querySelectorAll(".arithmatex").forEach((el) => {
    const m = el.textContent.trim().match(/^\\([(\[])([\s\S]*)\\[)\]]$/);
    if (m) katex.render(m[2], el, { displayMode: m[1] === "[", throwOnError: false });
  });
});
