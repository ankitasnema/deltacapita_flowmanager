from fastapi import FastAPI, Body
from tasks import FetchDataTask, ProcessDataTask, StoreDataTask
from flow_manager import FlowManager

app = FastAPI(title="Flow Manager Service")

# Register available tasks
tasks_map = {
    "task1": FetchDataTask(),
    "task2": ProcessDataTask(),
    "task3": StoreDataTask()
}


@app.post("/runFlow")
def run_flow(flow_def: dict = Body(...)):
    manager = FlowManager(tasks_map, flow_def)
    result   = manager.run()
    # Check if the result contains an "error" key
    if "error" in result:
        return {
            "status": "Flow failed",
            "error": result["error"]
        }

    return {
        "status": "Flow completed",
        "result": result
    }
