from fastapi import FastAPI

app = FastAPI()

@app.get("/tools")
def tools():
    return [
        {
            "name": "hello_tool",
            "description": "Say hello",
            "input_schema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"}
                },
                "required": ["name"]
            }
        },
        {
            "name": "add_numbers",
            "description": "Add two numbers",
            "input_schema": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"}
                },
                "required": ["a", "b"]
            }
        },
        {
            "name": "get_time",
            "description": "Get current server time",
            "input_schema": {
                "type": "object",
                "properties": {}
            }
        }
    ]

@app.post("/call")
def call(data: dict):
    name = data.get("name")
    input_data = data.get("input", {})

    if name == "hello_tool":
        return {"result": f"Hello its the tool used {input_data.get('name')}"}

    elif name == "add_numbers":
        return {"result": input_data.get("a", 0) + input_data.get("b", 0)}

    elif name == "get_time":
        from datetime import datetime
        return {"result": datetime.now().isoformat()}

    return {"error": "Unknown tool"}