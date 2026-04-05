from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MCP_SERVER = os.getenv("MCP_SERVER_URL")

# ✅ NEW: expose tools list
@app.get("/tools")
def list_tools():
    res = requests.get(f"{MCP_SERVER}/tools")
    return res.json()

@app.get("/")
def list_tools():
    res = requests.get(f"{MCP_SERVER}/tools")
    return res.json()

# ✅ existing: call tool
@app.post("/tool")
def tool_proxy(payload: dict):
    res = requests.post(f"{MCP_SERVER}/call", json=payload)
    return res.json()

@app.get("/api/config")
def config():
    return {
        "name": "MCP Bridge",
        "version": "1.0.0",
        "description": "MCP tool server",
        "endpoints": {
            "tools": "/tools",
            "execute": "/tool"
        }
    }

@app.get("/openapi.json")
def openapi_spec():
    return {
        "openapi": "3.0.0",
        "info": {
            "title": "MCP Bridge",
            "version": "1.0.0"
        },
        "paths": {
            "/tool": {
                "post": {
                    "summary": "Execute tool",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "name": {"type": "string"},
                                        "input": {"type": "object"}
                                    },
                                    "required": ["name", "input"]
                                }
                            }
                        }
                    },
                    "responses": {
                        "200": {
                            "description": "Tool response"
                        }
                    }
                }
            }
        }
    }