// Pop-up detail windows: any element with data-dialog="ID" opens <dialog id="ID">.
// Close with the close button, Esc (native) or a click on the backdrop.
document.addEventListener("click", (e) => {
  const opener = e.target.closest("[data-dialog]");
  if (opener) {
    const d = document.getElementById(opener.dataset.dialog);
    if (d && d.showModal) { e.preventDefault(); d.showModal(); }
    return;
  }
  if (e.target.closest("[data-dialog-close]")) {
    e.target.closest("dialog").close();
    return;
  }
  if (e.target.tagName === "DIALOG") e.target.close();  // click on backdrop
});
