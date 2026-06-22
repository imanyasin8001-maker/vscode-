// ── Grab HTML Elements ──
const taskInput = document.getElementById('taskInput')
const addBtn    = document.getElementById('addBtn')
const taskList  = document.getElementById('taskList')

// ── Add Task Function ──
function addTask() {

  // 1. Read what the user typed
  const taskText = taskInput.value.trim()

  // 2. If empty, do nothing
  if (taskText === '') {
    alert('Please type a task first!')
    return
  }

  // 3. Create the <li> element
  const li = document.createElement('li')
  li.classList.add('task-item')

  // 4. Create left side (circle + text) — clicking this marks task done
  const taskLeft = document.createElement('div')
  taskLeft.classList.add('task-left')

  // 5. Create the circle
  const circle = document.createElement('div')
  circle.classList.add('task-circle')

  // 6. Create the task text
  const text = document.createElement('span')
  text.classList.add('task-text')
  text.textContent = taskText

  // 7. Put circle and text inside taskLeft
  taskLeft.appendChild(circle)
  taskLeft.appendChild(text)

  // 8. Create the Delete button
  const deleteBtn = document.createElement('button')
  deleteBtn.classList.add('delete-btn')
  deleteBtn.textContent = 'Delete'

  // 9. Put taskLeft and deleteBtn inside the li
  li.appendChild(taskLeft)
  li.appendChild(deleteBtn)

  // 10. Add the li to the task list
  taskList.appendChild(li)

  // 11. Clear the input box
  taskInput.value = ''
  taskInput.focus()

  // 12. Remove empty message if it exists
  updateEmptyMessage()

  // ── Mark as Done (click the task left side) ──
  taskLeft.addEventListener('click', function () {
    li.classList.toggle('done')
    circle.classList.toggle('checked')
  })

  // ── Delete Task ──
  deleteBtn.addEventListener('click', function () {
    li.remove()
    updateEmptyMessage()
  })
}

// ── Show/hide empty message ──
function updateEmptyMessage() {
  const existing = taskList.querySelector('.empty-msg')

  if (taskList.querySelectorAll('.task-item').length === 0) {
    if (!existing) {
      const msg = document.createElement('li')
      msg.classList.add('empty-msg')
      msg.textContent = 'No tasks yet. Add one above!'
      taskList.appendChild(msg)
    }
  } else {
    if (existing) existing.remove()
  }
}

// ── Event Listeners ──

// Click the Add button
addBtn.addEventListener('click', addTask)

// Press Enter key in the input box
taskInput.addEventListener('keypress', function (e) {
  if (e.key === 'Enter') {
    addTask()
  }
})

// ── Show empty message on first load ──
updateEmptyMessage()
