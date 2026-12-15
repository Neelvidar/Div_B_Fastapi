from fastapi import FastAPI

app = FastAPI()

@app.get("/greet")
def test():
    return{
        "message":"Server is Running"
    }
@app.post("/addition")
def demo(a:int,b:int):
    return{
        "result":a+b
    }

@app.post("/subtraction")
def demo(a:int,b:int):
    return{
        "result":a-b
    }

@app.post("/multiplication")
def demo(a:int,b:int):
    return{
        "result":a*b
    }

@app.post("/division")
def demo(a:int,b:int):
    return{
        "result":a/b
    }