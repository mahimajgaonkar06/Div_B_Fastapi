from fastapi import FastAPI

app=FastAPI()

@app.post("/add")
def add(a:int,b:int):
    return{
        "result":a+b
    }

@app.post("/sub")
def add(a:int,b:int):
    return{
        "result":a-b
    }

@app.post("/multi")
def add(a:int,b:int):
    return{
        "result":a*b
    }


@app.post("/div")
def add(a:int,b:int):
    return{
        "result":a/b
    }