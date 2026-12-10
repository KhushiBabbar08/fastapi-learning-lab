from fastapi import FastAPI

app = FastAPI() #object of FastAPI class is created
#uvicorn is a server on which fast apis works

@app.get('/') #decorator to define the route for the root endpoint (/ mtlb home page)
def greet():
    return "Hello, welcome to FastAPI!"
