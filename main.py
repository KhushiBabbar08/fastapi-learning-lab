import json

from fastapi import FastAPI, HTTPException, Path, Query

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

#student_id is a path parameter that is passed in the URL. It is used to identify the student whose data we want to retrieve.

@app.get("/students/{student_id}")
def get_student_by_id(student_id: str = Path(..., description="The ID of the student to retrieve",example="S0014")): 
    # Three dots ... Means that the parameter is required and must be provided in the request. 
    #If the parameter is not provided, FastAPI will return a 422 Unprocessable Entity error.
    data = get_data()
    if student_id not in data:
                    raise HTTPException(
                        status_code=404,
                        detail=f"Student with ID {student_id} not found"
                    )
    return data[student_id]
            
    #QueryParameter is a parameter that is passed in the URL after the question mark (?). 
    # It is used to filter or sort the data that is returned by the endpoint.
    
    #Get all those students where major is History


@app.get("/major")    
def get_students_by_major(course:str = Query(None,
                                             description="Show students in this course",
                                             example="History")): #-> Query parameter is defined by adding a parameter to the function definition with a default value.
    data = get_data()

    if course is None:
          return data #If the course parameter is not provided, the function returns all the student data.
    
    filtered = {}
    for student_id, info in data.items(): #data.values() returns a view object that displays a list of all the values in the dictionary.
          if(info['major'].lower()==course.lower()):
                filtered[student_id] = info
    
    return filtered 


               