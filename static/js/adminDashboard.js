async function loadPending() {
  const res = await fetch("/api/v1/auth/admin/pending-users");
  const data = await res.json();
  let html = `
    <h2>Pending Users</h2>
    <table>
      <tr><th>S.No</th><th>Name</th><th>Email</th><th>Action</th></tr>`;
  data.forEach((u, i) => {
    html += `<tr>
      <td>${i + 1}</td><td>${u.full_name}</td><td>${u.email}</td>
      <td>
        <span class="action-btn" onclick="approveUser(${u.id})">Approve</span> | 
        <span class="action-btn" onclick="deleteUser(${u.id})">Delete</span>
      </td></tr>`;
  });
  html += `</table>`;
  document.getElementById("table-container").innerHTML = html;
}

async function loadApproved() {
  const res = await fetch("/api/v1/auth/admin/approved-users");
  const data = await res.json();
  let html = `
    <h2>Approved Users</h2>
    <table>
      <tr><th>S.No</th><th>Name</th><th>Email</th><th>Action</th></tr>`;
  data.forEach((u, i) => {
    html += `<tr>
      <td>${i + 1}</td><td>${u.full_name}</td><td>${u.email}</td>
      <td><span class="action-btn" onclick="deleteUser(${u.id})">Delete</span></td></tr>`;
  });
  html += `</table>`;
  document.getElementById("table-container").innerHTML = html;
}

async function loadLogs() {
  const res = await fetch("/api/v1/auth/admin/logs");
  const data = await res.json();
  let html = `
    <h2>User Logs</h2>
    <table>
      <tr><th>S.No</th><th>User</th><th>Action</th><th>Timestamp</th></tr>`;
  data.forEach((log, i) => {
    html += `<tr>
      <td>${i + 1}</td><td>${log.full_name}</td><td>${log.action}</td><td>${log.timestamp}</td></tr>`;
  });
  html += `</table>`;
  document.getElementById("table-container").innerHTML = html;
}

async function approveUser(id) {
  await fetch(`/api/v1/auth/admin/approve/${id}`, { method: "PUT" });
  loadPending();
}

async function deleteUser(id) {
  await fetch(`/api/v1/auth/admin/delete/${id}`, { method: "DELETE" });
  loadPending(); // refresh current view
}
