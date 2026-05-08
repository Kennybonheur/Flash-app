// Inline edit toggle for users table
function toggleEdit(id) {
  const nameSpan = document.getElementById('name-' + id);
  const editInput = document.getElementById('edit-' + id);
  const saveForm = document.getElementById('save-form-' + id);
  const editBtn = nameSpan.parentElement.closest('tr').querySelector('.btn--ghost');

  nameSpan.classList.add('hidden');
  editInput.classList.remove('hidden');
  editInput.focus();
  saveForm.classList.remove('hidden');
  editBtn.classList.add('hidden');
}

function cancelEdit(id) {
  const nameSpan = document.getElementById('name-' + id);
  const editInput = document.getElementById('edit-' + id);
  const saveForm = document.getElementById('save-form-' + id);
  const row = nameSpan.parentElement.closest('tr');
  const editBtn = row.querySelector('.btn--ghost:not([onclick*="save"])');

  nameSpan.classList.remove('hidden');
  editInput.classList.add('hidden');
  saveForm.classList.add('hidden');
  if (editBtn) editBtn.classList.remove('hidden');
}

function syncName(id) {
  const editInput = document.getElementById('edit-' + id);
  const saveNameInput = document.getElementById('save-name-' + id);
  saveNameInput.value = editInput.value;
}

// Auto-hide flash messages
document.addEventListener('DOMContentLoaded', () => {
  const flashes = document.querySelectorAll('.flash');
  flashes.forEach(f => {
    setTimeout(() => {
      f.style.transition = 'opacity 0.5s';
      f.style.opacity = '0';
      setTimeout(() => f.remove(), 500);
    }, 3500);
  });
});
