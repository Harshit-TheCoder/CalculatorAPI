from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np

app = FastAPI(title="Advanced NumPy Calculator API")

class CalcRequest(BaseModel):
    a: list  # can be a single number or list
    b: list = None  # optional, only for binary operations
    operation: str

@app.get("/")
def home():
    return {"message": "Welcome to Advanced NumPy Calculator API"}

@app.post("/calculate")
def calculate(data: CalcRequest):
    # Convert inputs to numpy arrays
    a = np.array(data.a, dtype=float)
    b = np.array(data.b, dtype=float) if data.b is not None else None

    # Basic operations
    if data.operation == "add":
        result = np.add(a, b)
    elif data.operation == "subtract":
        result = np.subtract(a, b)
    elif data.operation == "multiply":
        result = np.multiply(a, b)
    elif data.operation == "divide":
        with np.errstate(divide='ignore', invalid='ignore'):
            result = np.divide(a, b)

    # Extra NumPy functions
    elif data.operation == "mean":
        result = np.mean(a)
    elif data.operation == "median":
        result = np.median(a)
    elif data.operation == "std":
        result = np.std(a)
    elif data.operation == "dot":
        if b is None:
            return {"error": "Operation 'dot' requires both a and b"}
        result = np.dot(a, b)
    elif data.operation == "matmul":
        if b is None:
            return {"error": "Operation 'matmul' requires both a and b"}
        result = np.matmul(a, b)
    else:
        return {"error": "Invalid operation"}

    # Convert NumPy types to Python native
    if isinstance(result, np.ndarray):
        result = result.tolist()
    else:
        result = float(result)  # ensure JSON serializable

    return {
        "operation": data.operation,
        "a": data.a,
        "b": data.b,
        "result": result
    }
