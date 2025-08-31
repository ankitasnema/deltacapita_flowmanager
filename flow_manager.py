class FlowManager:
    def __init__(self, tasks_map, flow_def):
        self.tasks_map = tasks_map
        self.flow_def = flow_def

    def run(self):
        context = {}
        current_task_name = self.flow_def["flow"]["start_task"]

        while current_task_name != "end":
            # Validate task exists
            if current_task_name not in self.tasks_map:
                print(f"Unknown task {current_task_name}. Ending flow.")
                return {"error": f"Unknown task {current_task_name}", "context": context}

            task = self.tasks_map[current_task_name]
            print(f"Executing {current_task_name}...")

            result = task.execute(context)

            # If task failed → stop flow immediately
            if not result["success"]:
                print(f"Task {current_task_name} failed. Ending flow.")
                return {"error": f"{current_task_name} failed", "context": context}

            # Merge data into context
            context.update(result.get("data", {}))

            # Find next condition for this task
            condition = next(
                (c for c in self.flow_def["flow"]["conditions"]
                 if c["source_task"] == current_task_name),
                None
            )

            # Move to next task (or end if no condition)
            current_task_name = condition["target_task_success"] if condition else "end"

        print("Flow completed.")
        return context
