import unittest
import os
import sys
import json
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import todo


class TestTodoApp(unittest.TestCase):

    def setUp(self):
        """Use a temporary file for each test so tests don't affect each other."""
        self.tmp = tempfile.NamedTemporaryFile(
            suffix=".json", delete=False, mode="w"
        )
        self.tmp.write("[]")
        self.tmp.close()
        todo.DATA_FILE = self.tmp.name

    def tearDown(self):
        os.unlink(self.tmp.name)

    # ── add_task ──────────────────────────────────────────────────────────────

    def test_add_task_returns_task(self):
        task = todo.add_task("Buy groceries")
        self.assertEqual(task["title"], "Buy groceries")
        self.assertEqual(task["priority"], "Medium")
        self.assertFalse(task["done"])

    def test_add_task_auto_increments_id(self):
        t1 = todo.add_task("Task one")
        t2 = todo.add_task("Task two")
        self.assertEqual(t1["id"], 1)
        self.assertEqual(t2["id"], 2)

    def test_add_task_with_priority_and_due(self):
        task = todo.add_task("Urgent task", priority="High", due_date="2025-12-31")
        self.assertEqual(task["priority"], "High")
        self.assertEqual(task["due_date"], "2025-12-31")

    def test_add_task_strips_whitespace(self):
        task = todo.add_task("  Clean desk  ")
        self.assertEqual(task["title"], "Clean desk")

    def test_add_task_persists_to_file(self):
        todo.add_task("Persisted task")
        tasks = todo.load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["title"], "Persisted task")

    # ── complete_task ─────────────────────────────────────────────────────────

    def test_complete_task_marks_done(self):
        task = todo.add_task("Finish report")
        result = todo.complete_task(task["id"])
        self.assertTrue(result)
        tasks = todo.load_tasks()
        self.assertTrue(tasks[0]["done"])

    def test_complete_task_returns_false_for_missing_id(self):
        result = todo.complete_task(999)
        self.assertFalse(result)

    # ── delete_task ───────────────────────────────────────────────────────────

    def test_delete_task_removes_task(self):
        task = todo.add_task("To be deleted")
        result = todo.delete_task(task["id"])
        self.assertTrue(result)
        self.assertEqual(len(todo.load_tasks()), 0)

    def test_delete_task_returns_false_for_missing_id(self):
        result = todo.delete_task(999)
        self.assertFalse(result)

    def test_delete_does_not_remove_other_tasks(self):
        t1 = todo.add_task("Keep me")
        t2 = todo.add_task("Delete me")
        todo.delete_task(t2["id"])
        tasks = todo.load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["title"], "Keep me")

    # ── get_tasks ─────────────────────────────────────────────────────────────

    def test_get_tasks_filter_pending(self):
        todo.add_task("Pending task")
        t2 = todo.add_task("Done task")
        todo.complete_task(t2["id"])
        pending = todo.get_tasks(filter_by="pending")
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]["title"], "Pending task")

    def test_get_tasks_filter_done(self):
        t1 = todo.add_task("Done task")
        todo.add_task("Pending task")
        todo.complete_task(t1["id"])
        done = todo.get_tasks(filter_by="done")
        self.assertEqual(len(done), 1)
        self.assertTrue(done[0]["done"])

    def test_get_tasks_sort_by_priority(self):
        todo.add_task("Low task", priority="Low")
        todo.add_task("High task", priority="High")
        todo.add_task("Medium task", priority="Medium")
        tasks = todo.get_tasks(sort_by="priority")
        self.assertEqual(tasks[0]["priority"], "High")
        self.assertEqual(tasks[1]["priority"], "Medium")
        self.assertEqual(tasks[2]["priority"], "Low")

    def test_get_tasks_filter_by_priority_level(self):
        todo.add_task("High one", priority="High")
        todo.add_task("Medium one", priority="Medium")
        tasks = todo.get_tasks(filter_by="high")
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["priority"], "High")

    # ── clear_done ────────────────────────────────────────────────────────────

    def test_clear_done_removes_completed(self):
        t1 = todo.add_task("Keep")
        t2 = todo.add_task("Remove")
        todo.complete_task(t2["id"])
        removed = todo.clear_done()
        self.assertEqual(removed, 1)
        tasks = todo.load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["title"], "Keep")

    def test_clear_done_returns_zero_when_none(self):
        todo.add_task("Active task")
        removed = todo.clear_done()
        self.assertEqual(removed, 0)


if __name__ == "__main__":
    unittest.main()
