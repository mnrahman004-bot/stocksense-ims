// Chart rendering functions for dashboard analytics.
function renderSalesPurchasesChart(canvasId, summary) {
  const ctx = document.getElementById(canvasId);
  if (!ctx) return;

  new Chart(ctx, {
    type: "bar",
    data: {
      labels: ["Stock In", "Stock Out"],
      datasets: [{
        label: "Quantity",
        data: [summary.IN || 0, summary.OUT || 0],
        backgroundColor: ["#198754", "#dc3545"],
      }],
    },
  });
}

function renderCategoryChart(canvasId, categories) {
  const ctx = document.getElementById(canvasId);
  if (!ctx) return;

  new Chart(ctx, {
    type: "pie",
    data: {
      labels: categories.map((item) => item.category),
      datasets: [{
        data: categories.map((item) => item.qty),
      }],
    },
  });
}

function renderStockTrendChart(canvasId, transactions) {
  const ctx = document.getElementById(canvasId);
  if (!ctx) return;

  const ordered = [...transactions].slice(0, 20).reverse();
  new Chart(ctx, {
    type: "line",
    data: {
      labels: ordered.map((item) => new Date(item.date).toLocaleDateString()),
      datasets: [{
        label: "Transaction Quantity",
        data: ordered.map((item) => item.quantity),
        borderColor: "#0d6efd",
        tension: 0.2,
      }],
    },
  });
}
