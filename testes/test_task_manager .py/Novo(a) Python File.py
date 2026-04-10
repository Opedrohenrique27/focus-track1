from src.task_manager import TaskManager

def test_add_task():
    manager = TaskManager()
    manager.add_task("teste")
    tasks = manager.list_tasks()
    assert len(tasks) >= 1