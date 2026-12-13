import json

from fastapi import FastAPI, HTTPException

app = FastAPI() #object of FastAPI class is created
#uvicorn is a server on which fast apis works

@app.get('/') #decorator to define the route for the root endpoint (/ mtlb home page)
def greet():
    return "Hello, welcome to FastAPI!"

#Http methods: GET, POST, PUT, DELETE, PATCH
#Get method is used to retrieve data from the server. It is a read-only operation and does not modify any data on the server.
#Post method is used to send data to the server to create a new resource. It is used when you want to submit data to the server for processing, such as creating a new user or adding a new item to a database.
#Put method is used to update an existing resource on the server. It is used when you want to modify an existing item in the database.
#Delete method is used to delete a resource from the server. It is used when you want to remove an item from the database.
#Patch method is used to partially update an existing resource on the server. It is used when you want to modify only specific fields of an existing item in the database.

@app.get('/hello')
def newfunction():
    return "Hello, this is a GET request!"

#Json can be load in 2 ways : Load(Jab data le kr k aate hai) or dump (Jab data dalte hai)


def get_data(): #This is called helper function
    with open("students.json","r") as file:
        return json.load(file) #json.load() is used to load the data from the file and return it as a python object

#To read all the students data from the json file, we can create a GET endpoint that returns the data as a JSON response.

@app.get('/students')
def read_students():
    data = get_data() #get_data() function is called to get the data from the json file
    return data #data is returned as a JSON response


#Raise Exception In FastAPI, we can raise exceptions using the HTTPException class from the fastapi module. 
# This allows us to return an error response with a specific status code and message when certain conditions are not met.

@app.get("/students/{student_id}")
def get_student_by_id(student_id: str):
    data = get_data()
    if student_id not in data:
                    raise HTTPException(
                        status_code=404,
                        detail=f"Student with ID {student_id} not found"
                    )
    return data[student_id]
            
    
            