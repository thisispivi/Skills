#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
cat > package.json <<'JSON'
{ "name": "reports-app", "private": true, "type": "module", "scripts": { "test": "node --test" } }
JSON
cat > src/reports.js <<'JS'
export function reportRows(sales) {
  return sales.map((s) => ({ month: s.month, total: s.items.reduce((a, i) => a + i.price, 0) }));
}

export function renderReportsPage(rows) {
  return `<h1>Reports</h1><table>${rows.map((r) => `<tr><td>${r.month}</td><td>${r.total}</td></tr>`).join("")}</table>`;
}
JS
