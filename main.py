from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
from scipy import stats  # for mode calculation
import numexpr as ne

app = FastAPI(title="Advanced NumPy Calculator API")

class CalcRequest(BaseModel):
    a: list  # can be a single number or list
    b: list = None  # optional for some operations

class ExpressionRequest(BaseModel):
    expression: str

@app.get("/")
def home():
    return {"message": "Welcome to Advanced NumPy Calculator API go to /docs to access Advanced Calculator"}

# -------------------- Basic Operations --------------------

@app.post("/addition")
def addition(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    b = np.array(data.b, dtype=float)
    return {"result": np.add(a, b).tolist()}

@app.post("/subtraction")
def subtraction(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    b = np.array(data.b, dtype=float)
    return {"result": np.subtract(a, b).tolist()}

@app.post("/multiplication")
def multiplication(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    b = np.array(data.b, dtype=float)
    return {"result": np.multiply(a, b).tolist()}

@app.post("/division")
def division(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    b = np.array(data.b, dtype=float)
    with np.errstate(divide='ignore', invalid='ignore'):
        result = np.divide(a, b)
    return {"result": result.tolist()}

@app.post("/evaluate_expression")
def evaluate(data: ExpressionRequest):
    try:
        result = ne.evaluate(data.expression)
        return {"expression" : data.expression, "result" : float(result)}
    except Exception as e:
        return str(e)

# -------------------- Statistical Operations --------------------

@app.post("/mean")
def mean(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    return {"result": float(np.mean(a))}

@app.post("/median")
def median(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    return {"result": float(np.median(a))}

@app.post("/mode")
def mode(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    mode_result = stats.mode(a, keepdims=True)
    return {"mode": mode_result.mode.tolist(), "count": mode_result.count.tolist()}

@app.post("/standard_deviation")
def standard_deviation(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    return {"result": float(np.std(a))}

# -------------------- Matrix Operations --------------------

@app.post("/matrix_multiplication")
def matrix_multiplication(data: CalcRequest):
    a = np.array(data.a, dtype=float)
    b = np.array(data.b, dtype=float)
    return {"result": np.matmul(a, b).tolist()}









































# from fastapi import FastAPI
# from pydantic import BaseModel
# import numpy as np

# app = FastAPI(title="Advanced NumPy Calculator API")

# class CalcRequest(BaseModel):
#     a: list  # can be a single number or list
#     b: list = None  # optional, only for binary operations
#     operation: str

# @app.get("/")
# def home():
#     return {"message": "Welcome to Advanced NumPy Calculator API"}

# @app.post("/addition")
# def add(data: CalcRequest):
#     pass

# @app.post("/subtraction")
# def add(data: CalcRequest):
#     pass

# @app.post("/multiplication")
# def add(data: CalcRequest):
#     pass

# @app.post("/division")
# def add(data: CalcRequest):
#     pass

# @app.post("/mean")
# def add(data: CalcRequest):
#     pass

# @app.post("/median")
# def add(data: CalcRequest):
#     pass

# @app.post("/mode")
# def add(data: CalcRequest):
#     pass

# @app.post("/standard_deviation")
# def add(data: CalcRequest):
#     pass

# @app.post("/matrix_multiplication")
# def add(data: CalcRequest):
#     pass

# @app.post("/calculate")
# def calculate(data: CalcRequest):
#     # Convert inputs to numpy arrays
#     a = np.array(data.a, dtype=float)
#     b = np.array(data.b, dtype=float) if data.b is not None else None

#     # Basic operations
#     if data.operation == "add":
#         result = np.add(a, b)
#     elif data.operation == "subtract":
#         result = np.subtract(a, b)
#     elif data.operation == "multiply":
#         result = np.multiply(a, b)
#     elif data.operation == "divide":
#         with np.errstate(divide='ignore', invalid='ignore'):
#             result = np.divide(a, b)

#     # Extra NumPy functions
#     elif data.operation == "mean":
#         result = np.mean(a)
#     elif data.operation == "median":
#         result = np.median(a)
#     elif data.operation == "std":
#         result = np.std(a)
#     elif data.operation == "dot":
#         if b is None:
#             return {"error": "Operation 'dot' requires both a and b"}
#         result = np.dot(a, b)
#     elif data.operation == "matmul":
#         if b is None:
#             return {"error": "Operation 'matmul' requires both a and b"}
#         result = np.matmul(a, b)
#     else:
#         return {"error": "Invalid operation"}

#     # Convert NumPy types to Python native
#     if isinstance(result, np.ndarray):
#         result = result.tolist()
#     else:
#         result = float(result)  # ensure JSON serializable

#     return {
#         "operation": data.operation,
#         "a": data.a,
#         "b": data.b,
#         "result": result
#     }
