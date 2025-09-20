# calculator.py
# A simple calculator with add and subtract functions
from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get("/add")
def add(a, b):
    """Add two numbers and return the result."""
    return float(a) + float(b)


@app.get("/subtract")
def subtract(a, b):
    """Subtract b from a and return the result."""
    return float(a) - float(b)


# Main program
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    print("Calculator service is running on port 8000")
