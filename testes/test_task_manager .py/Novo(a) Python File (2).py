def test_add_task():
    tasks = []
    tasks.append("Estudar")
    assert tasks == ["Estudar"]

def test_empty_task():
    tasks = []
    task = ""
    if task:
        tasks.append(task)
    assert len(tasks) == 0

def test_remove_invalid():
    tasks = ["A"]
    index = 5
    if index < len(tasks):
        tasks.pop(index)
    assert tasks == ["A"]