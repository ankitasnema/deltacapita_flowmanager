class Task:
    def execute(self, context: dict) -> dict:
        raise NotImplementedError("Each task must implement execute()")


class FetchDataTask(Task):
    def execute(self, context):
        try:
            data = {"user": "Ankita Nema"}  # Mock fetching
            if not data.get("user"):
                return {"success": False, "error": "FetchDataTask failed: user is missing or empty"}
            return {"success": True, "data": {"data": data}}
        except Exception as e:
            return {"success": False, "error": str(e)}


class ProcessDataTask(Task):
    def execute(self, context):
        if "data" in context:
            processed = context["data"]["user"].upper()
            return {"success": True, "data": {"processed": processed}}
        return {"success": False}


class StoreDataTask(Task):
    def execute(self, context):
        if "processed" in context:
            print(f"Storing data: {context['processed']}")
            return {"success": True}
        return {"success": False}
