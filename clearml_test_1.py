from clearml import Task

task = Task.init(
    project_name="Sandbox / ClearML Test",
    task_name="hello_clearml121",
)

print("Hello ClearML")
print("Task ID:", task.id)