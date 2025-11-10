async function fetchRates() {
  try {
    const resp = await fetch("/v1/rates/monobank");
    if (!resp.ok) throw new Error("Помилка API");
    const data = await resp.json();

    const tbody = document.querySelector("#rates tbody");
    tbody.innerHTML = "";

    data.forEach((rate) => {
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td>${rate.ccy}</td>
        <td>${rate.base_ccy}</td>
        <td>${rate.buy ?? "-"}</td>
        <td>${rate.sale ?? "-"}</td>
        <td>${rate.bank}</td>
      `;
      tbody.appendChild(tr);
    });
  } catch (e) {
    console.error(e);
    const tbody = document.querySelector("#rates tbody");
    tbody.innerHTML = `<tr><td colspan="4">Не вдалося завантажити курси.</td></tr>`;
  }
}

window.addEventListener("DOMContentLoaded", fetchRates);
setInterval(fetchRates, 60000);
