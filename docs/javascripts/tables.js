// Phone layout for tables: copy each column header onto its cells as data-label,
// so CSS can stack every row into a labelled card on small screens (bpi.css).
document.querySelectorAll(".md-typeset table").forEach((table) => {
  const heads = [...table.querySelectorAll("thead th")].map((th) => th.textContent.trim());
  if (!heads.length) return;
  table.dataset.biaStack = "";
  table.querySelectorAll("tbody tr").forEach((tr) => {
    [...tr.children].forEach((td, i) => { td.dataset.label = heads[i] || ""; });
  });
});
