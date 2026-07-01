from fastapi import FastAPI, HTTPException, Depends
from database import Base, engine, get_db, SessionLocal
from models import Patient
from schemas import BaseModel, RegisterSchema, LoginSchema, UpdateProfileSchema
from passlib.context import CryptContext  
from jose import jwt
from datetime import datetime, timedelta, timezone
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind = engine)

# create password hashing object
pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")

SECRET_KEY = "hospital_secret_key"

ALGORITHM = "HS256"

# token expiry time 
ACCESS_TOKEN_EXPIRE_MINUTES = 30
# the jwt access token will remain valid for 30 minutes after it is generated

# create a function to generate a JWT access token 
def create_acess_token(data: dict):
    
    # make a copy of the user data(payload)
    # create a copy so we can safely add the expiry time w/o changing the original data
    to_encode = data.copy()
    
    # calculate the token expiry time
    # current UTC time + token expiry duration (e.g 30 min)
    expire = datetime.now(timezone.utc) + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # add the expiry time to the payload
    # after this time, the token will no longer be valid
    to_encode.update({"exp": expire})
    
    # generate the JWT token
    # the payload is digitally signed using the secret key and algorithm
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    # return the generated JWT token to the user
    # this token will be used to access protected APIs
    return token

@app.post("/register")
def register_user(user: RegisterSchema, db = Depends(get_db)):
    
    existing_user = db.query(Patient).filter(Patient.username == user.username).first()
    
    if existing_user:
        raise HTTPException(status_code = 400, detail = "Username already exists")
    
    hashed_password = pwd_context.hash(user.password)
    
    new_user = Patient(
        username = user.username,
        password = hashed_password,
        role = user.role,
        patient_name = user.patient_name,
        age = user.age,
        gender = user.gender,
        blood_group = user.blood_group,
        mobile = user.mobile,
        email = user.email)
    
    db.add(new_user)
    
    db.commit()
    
    db.refresh(new_user)
    
    return {"message":"Patient Registered Successfully"}

@app.post("/login")
def login_user(user:LoginSchema, db = Depends(get_db)):
    
    existing_user = db.query(Patient).filter(Patient.username == user.username).first()
    
    if not existing_user:
        raise HTTPException(status_code = 404, detail = "User Not Found")
    
    if not pwd_context.verify(user.password, existing_user.password):
        raise HTTPException(status_code = 401, detail = "Invalid Password")
    
    # create payload
    payload = {"sub": existing_user.username, "role": existing_user.role}
    # create the payload containing the user's username and role, and this information will be stored in the JWT token
    
    # generate a JWT access token using the payload
    access_token = create_acess_token(payload)
    
    # return the generated JWT token, and specify that use this token in the Auhtorization header with the Bearer prefix
    return {"access_token": access_token, "token_type": "bearer"}

# this API verifies the user's login credentials, creates a JWT token containing theuser's details, and returns 
# the token for accessing protected APIs which we will create later


# as per day 2
# JWTError is used to catch invalid JWT tokens (wrong, expired, modified)
from jose import JWTError

# import bearer authentication, reads the authorization header (Authorization: Bearer yuJhbGc)
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# import authorization credentials, stores the token sent by the user

# create bearer object, as it automatically extracts (Bearer eyJhbGc......)
security = HTTPBearer()

# function to verify the JWT token received in the Authorization header
def verify_token(credential: HTTPAuthorizationCredentials = Depends(security)):
# Depends(security), automatically extracts the token from the request header, while
# credentials, stored the Authorization header containing the Bearer token
# OR
# Depends(security) automatically extracts the Authorization header.
# It validates that it uses the Bearer scheme and stores the result
# in the 'credentials' object, which contains:
# credentials.scheme -> "Bearer"
# credentials.credentials -> the actual JWT token
    try: 
    # try to validate    
        token = credential.credentials
        # extract only the jWT token from the Authorization header, e.g, "Bearer <token>" --> "<token>"
        
        # decode token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # verify the token using the secret key and algorithm, if valid, extract the user information (payload)
        
        return payload
        # return the decoded the user information stored insidee the token
    except JWTError:
    # execute if the token is invalid, or has been modified    
        raise HTTPException(status_code = 401, detail ="Invalid token")
        # return an unauthorized access error
        
# this function extracts the JWT token from the Authorization Header, verifies it, and returns the user information if the tokne is valid.

@app.get("/protected")
def protected_route(payload: dict = Depends(verify_token)):
# it allows access only after the JWT token is successfully verified and payload contains the user    
# information extracted from the token
    
    return{"message": "Access Granted", "payload": payload}

# now go to postman and verify it where it means your JWT token is valid, the user vivek123 is authenticated,
# has the role Patient, and the token will expire at the specified time (exp).


# create endpoint for profile
@app.get("/profile")
def get_profile(payload: dict = Depends(verify_token), db = Depends(get_db)):
    
    # extract the username stored inside the JWT
    username  = payload["sub"]
    
    #verify user
    existing_user = db.query(Patient).filter(Patient.username == username).first()
    
    if not existing_user:
        raise HTTPException( status_code = 404, detail = "User not found")
    
    return {
        
        "id": existing_user.id,
        
        "username": existing_user.username,
        
        "role": existing_user.role,
        
        "patient_name": existing_user.patient_name,
        
        "age": existing_user.age,
        
        "gender": existing_user.gender,
        
        "blood_group": existing_user.blood_group,
        
        "mobile": existing_user.mobile,
        
        "email": existing_user.email
    }
    
# /protected only verifies the JWT token, whereas /profile also needs to query the database,
# so it requires db= Depends(get_db)

# endpoint for updating profile
@app.put("/update_profile")
def update_profile(updated_user: UpdateProfileSchema, payload: dict = Depends(verify_token), db= Depends(get_db)):
    
    # extract the username stored inside the JWT
    username = payload["sub"]
    
    existing_user = db.query(Patient).filter(Patient.username == username).first()
    
    if not existing_user:
        raise HTTPException(status_code = 404, detail = "User not found")
    
    existing_user.patient_name = updated_user.patient_name
    
    existing_user.age = updated_user.age
    
    existing_user.gender = updated_user.gender
    
    existing_user.blood_group = updated_user.blood_group
    
    existing_user.mobile = updated_user.mobile
    
    existing_user.email = updated_user.email
    
    db.commit()
    
    db.refresh(existing_user)
    
    return {"message": "Profile updated successfully"}

# as per day 3
# uploading a file

# import UploadFile
from fastapi import UploadFile

from fastapi import File

import os
# file handling ke liye import os

os.makedirs("uploads", exist_ok = True)
# create the uploads folder if it doesn't exist, and do nothing if the folder already exists

# create endpoint for uploading medical report
@app.post("/upload_report")
def upload_report(file: UploadFile = File(...), payload: dict = Depends(verify_token)):
    # here, UploadFile specifies, what kind of data am i expecting (ans is a file, and it can be of any type)
    #File(...) spefies, is this file required (ans is yes, make it mandatory)
    # verify_token() checks the user's JWT token before allowing to upload the file
    
    file_path = f"uploads/{file.filename}"
    # create the location where you want to save the uploaded file
    # now, suppose the uploaded file is blood_report.pdf then file_path becomes uploads/blood_report.pdf
    
    with open(file_path, "wb") as saved_file:
        
        # when the user uploads a file, it is in FastAPI's memory(RAM)
        # it creates a new blank file, copies the uploaded file data from FastAPI's memory into it,
        # and saves it permanently in the uploads folder
        # wb here is write binary, which will convert the file into binary form and then convert it into python  and then python tries to understand it, fir apni smjh se file bnaega and saved file is saved permanently in the folder
        saved_file.write(file.file.read())
        
    # extract username
    username = payload["sub"]
    
    return{"message": "Medical Report Uploaded Successfully", "filename": file.filename, "uploaded_by": username}


# this API first verifies the user's JWT token, then uploads the medical report and saves it in the uploads folder
