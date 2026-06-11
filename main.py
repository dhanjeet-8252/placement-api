from fastapi import FastAPI
from pydantic import computed_field, BaseModel, Field
from typing import Literal, Annotated
import pickle
import pandas as pd
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware



all_branches= ["B.Sc","B.Tech_CSE","B.Tech_Civil","B.Tech_ECE" ,"B.Tech_IT","B.Tech_ME" ,"BCA", "MCA"  ]
branch_name= ["Branch_B.Sc","Branch_B.Tech_CSE","Branch_B.Tech_Civil","Branch_B.Tech_ECE" ,"Branch_B.Tech_IT","Branch_B.Tech_ME" ,"Branch_BCA", "Branch_MCA"  ]

with open("placement_model.pkl",'rb') as f:
    model= pickle.load(f)
app= FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



class UserInput(BaseModel):
    age: Annotated[int,Field(..., ge=0,le=120, description="Enter your age")]
    gender: Annotated[str, Field(...,description="Select your gender")]
    communication_skills: Annotated[int, Field(...,ge=0,le=10, description="Enter your value between 0 and 10")]
    projects: Annotated[int, Field(..., ge=0,le=10, description="Enter value between 0 and 10")]
    cgpa: Annotated[float, Field(...,ge=0,le=10.0 , decription="Enter your Cgpa")]
    soft_skills: Annotated[int, Field(..., ge=0,le=10, description="Enter your soft_skills between 0 and 10")]
    apptitude_marks: Annotated[int, Field(...,ge=0,le=100,description="Enter marks between 0 and 100")]
    certifications: Annotated[int, Field(..., ge=0, le=10,description="Enter number of certificate max 10")]
    backlogs:Annotated[int, Field(..., ge=0,le=10,description='Enter number of active backlogs max 10')]
    branch:Annotated[str, Field(...,description="select your branch")]
    coding_skills:Annotated[int, Field(..., ge=0,le=10,description="Enter values between 0 and 10")]
    internships: Annotated[int,Field(..., ge=0,le=10,description="Enter number of internships you have done (max 10)")]

@app.post('/predict')
def predict(data:UserInput):
    branch_list=[]
    for branch in all_branches:
        if(data.branch== branch):
            branch_list.append(1)
        else:
            branch_list.append(0)
    input={
        'Age': data.age,
        'CGPA': data.cgpa,
        'Internships': data.internships,
        'Projects': data.projects,
        'Coding_Skills':data.coding_skills,
        'Communication_Skills': data.communication_skills,
        'Aptitude_Test_Score': data.apptitude_marks,
        'Soft_Skills_Rating':data.soft_skills, 
        'Certifications': data.certifications,     
        'Backlogs': data.backlogs
    }
    df1= pd.DataFrame([input])
    df2= pd.DataFrame([branch_list],columns=branch_name)
    complete_df= pd.concat([df1,df2],axis=1)
    if data.gender == "Male":
        complete_df["Gender_Male"] = 1
    else:
        complete_df["Gender_Male"] = 0
    
    prediction = int(model.predict(complete_df)[0])
    return JSONResponse(status_code=200, content={'predicted_value':prediction})











