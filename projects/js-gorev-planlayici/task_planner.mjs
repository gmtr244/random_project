#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const DATA_FILE = path.join(path.dirname(new URL(import.meta.url).pathname), 'tasks.json');

function loadTasks() {
  if (!fs.existsSync(DATA_FILE)) return [];
  return JSON.parse(fs.readFileSync(DATA_FILE, 'utf-8'));
}

function saveTasks(tasks) {
  fs.writeFileSync(DATA_FILE, JSON.stringify(tasks, null, 2), 'utf-8');
}

function addTask(title, priority = 'medium') {
  const tasks = loadTasks();
  const task = { id: tasks.length + 1, title, priority, done: false };
  tasks.push(task);
  saveTasks(tasks);
  return task;
}

function completeTask(id) {
  const tasks = loadTasks();
  const task = tasks.find((t) => t.id === id);
  if (!task) throw new Error('Task not found');
  task.done = true;
  saveTasks(tasks);
  return task;
}

function summary() {
  const tasks = loadTasks();
  const done = tasks.filter((t) => t.done).length;
  const pending = tasks.length - done;
  return { total: tasks.length, done, pending };
}

const [,, cmd, ...rest] = process.argv;

if (cmd === 'add') {
  const [title, priority] = rest;
  if (!title) throw new Error('Usage: add <title> [priority]');
  const task = addTask(title, priority || 'medium');
  console.log(`Added #${task.id} - ${task.title}`);
} else if (cmd === 'done') {
  const id = Number(rest[0]);
  const task = completeTask(id);
  console.log(`Completed #${task.id} - ${task.title}`);
} else if (cmd === 'summary') {
  const info = summary();
  console.log(`Total:${info.total} Done:${info.done} Pending:${info.pending}`);
} else {
  console.log('Commands: add, done, summary');
}

export { loadTasks, saveTasks, addTask, completeTask, summary, DATA_FILE };
