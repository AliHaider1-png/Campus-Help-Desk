// Lab After Hours: in-person handoff for a static website.
const fixes = {
  "Wi-Fi": [
    "Check that Wi-Fi is on and airplane mode is off.",
    "Select the campus network listed on the lab noticeboard and reconnect.",
    "Try opening a course page. If it fails, note whether nearby desks have the same problem."
  ],
  Display: [
    "Move the mouse or press Shift to wake the display.",
    "Check the monitor’s power light and brightness controls.",
    "If the image is blurry, check the recommended resolution in Display settings. Ask staff before changing shared settings."
  ],
  Printing: [
    "Check the printer name in the print dialog against the label on the device.",
    "Look for a message on the printer screen, such as “Paper jam” or “Out of paper”.",
    "Check the queue for your job before sending another copy. Leave any jam for the lab assistant."
  ],
  Login: [
    "Check Caps Lock and the keyboard language.",
    "Confirm the sign-in format on the lab noticeboard.",
    "If you still can’t sign in, note the error message and ask the lab assistant for help. Keep your password private."
  ]
};

const byId = id => document.getElementById(id);
const quickFix = byId("quickfix-modal");
const report = byId("report-modal");
const myReports = byId("my-reports-modal");
const form = byId("report-form");
const storageKey = "cs117.reports.v1";
let reports = [];
let temporary = false;

try {
  const saved = JSON.parse(sessionStorage.getItem(storageKey) || "[]");
  if (Array.isArray(saved)) reports = saved;
} catch {
  temporary = true;
}

function element(tag, text) {
  const node = document.createElement(tag);
  node.textContent = text;
  return node;
}

function updateList() {
  const list = byId("my-reports-list");
  list.replaceChildren();
  byId("count").hidden = reports.length === 0;
  byId("count").textContent = reports.length;
  byId("hint").textContent = reports.length
    ? "Show this summary to the lab assistant. Nothing is sent automatically. " +
      (temporary ? "Download a copy before reloading." : "Closing this tab clears your reports.")
    : "No reports in this tab yet. Prepare one to show the lab assistant.";

  reports.forEach((entry, index) => {
    const card = document.createElement("article");
    const title = entry.device + " · " + entry.category + " · " + entry.room;
    const heading = element("h3", title);
    heading.className = "label";
    const download = element("button", "Download .txt");
    download.onclick = () => {
      const text = "Campus Help Desk\n" + title + "\n\n" + entry.notes + "\n";
      const file = new Blob([text], {type: "text/plain;charset=utf-8"});
      const link = document.createElement("a");
      link.href = URL.createObjectURL(file);
      link.download = "Report-" + entry.device + ".txt";
      link.click();
      setTimeout(() => URL.revokeObjectURL(link.href), 1000);
    };
    const remove = element("button", "Remove");
    remove.onclick = () => {
      if (remove.textContent === "Remove") {
        remove.textContent = "Confirm removal";
        return;
      }
      reports.splice(index, 1);
      saveReports();
      byId("new-report").focus();
    };
    remove.onblur = () => { remove.textContent = "Remove"; };
    card.append(heading, element("p", entry.notes), download, remove);
    list.append(card);
  });
}

function saveReports() {
  try {
    sessionStorage.setItem(storageKey, JSON.stringify(reports));
  } catch {
    temporary = true;
  }
  updateList();
}

document.querySelectorAll(".close").forEach(button => {
  button.onclick = () => button.closest("dialog").close();
});

function startReport(category = "") {
  form.elements.category.value = category;
  report.showModal();
  form.elements.device.focus();
}

document.querySelectorAll("[data-quickfix]").forEach(button => {
  button.onclick = () => {
    const category = button.dataset.quickfix;
    byId("qf-title").textContent = category + " checklist";
    byId("qf-steps").replaceChildren(...fixes[category].map(step => element("li", step)));
    byId("qf-report-btn").onclick = () => {
      quickFix.close();
      startReport(category);
    };
    quickFix.showModal();
  };
});

byId("open-report-modal-btn").onclick = () => startReport();
byId("report-again").onclick = () => startReport();
byId("open-my-reports-btn").onclick = () => {
  updateList();
  myReports.showModal();
};
byId("new-report").onclick = () => {
  myReports.close();
  startReport();
};

form.oninput = event => event.target.setCustomValidity("");
form.onsubmit = event => {
  event.preventDefault();
  for (const field of form.querySelectorAll("[required]")) {
    if (!field.value.trim()) {
      field.setCustomValidity("Please enter a value.");
      field.reportValidity();
      return;
    }
  }
  const fields = form.elements;
  reports.unshift({
    device: fields.device.value.toUpperCase(),
    room: fields.room.value.trim(),
    category: fields.category.value,
    notes: fields.notes.value.trim()
  });
  saveReports();
  form.reset();
  report.close();
  myReports.showModal();
};
updateList();
