// Header title ("Bioimage Analysis Service") links to home, like the logo.
document.addEventListener("click", (e) => {
  if (!e.target.closest(".md-header__title")) return;
  const home = document.querySelector(".md-header__button.md-logo");
  if (home && home.href) window.location.href = home.href;
});
