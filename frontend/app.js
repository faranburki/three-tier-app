const statusEl = document.getElementById('status');
const listEl = document.getElementById('task-list');
const form = document.getElementById('task-form');
const input = document.getElementById('task-input');

async function checkHealth() {
  try {
    const res = await fetch('/api/health');
    const data = await res.json();
    if (data.database === 'connected') {
      statusEl.textContent = 'Backend: connected | Database: connected';
      statusEl.className = 'ok';
    } else {
      throw new Error('database not connected');
    }
  } catch (e) {
    statusEl.textContent = 'Backend or database not reachable';
    statusEl.className = 'err';
  }
}

async function loadTasks() {
  const res = await fetch('/api/tasks');
  const tasks = await res.json();
  listEl.innerHTML = '';
  tasks.forEach(task => {
    const li = document.createElement('li');
    li.className = 'task-item';
    const span = document.createElement('span');
    span.className = 'task-title';
    span.textContent = task.title;
    const del = document.createElement('button');
    del.className = 'delete-btn';
    del.textContent = 'Delete';
    del.onclick = async () => {
      await fetch('/api/tasks/' + task.id, { method: 'DELETE' });
      loadTasks();
    };
    li.appendChild(span);
    li.appendChild(del);
    listEl.appendChild(li);
  });
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const title = input.value.trim();
  if (!title) return;
  await fetch('/api/tasks', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title })
  });
  input.value = '';
  loadTasks();
});

checkHealth();
loadTasks();
