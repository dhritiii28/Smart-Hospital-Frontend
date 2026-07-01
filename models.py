from sqlalchemy import Column, Integer, String

# import Base class
from database import Base

# create hospital_users table
# create a class named Patient that defines the structure of the hospital_users table
class Patient(Base):
    
    __tablename__ = "hospital_users"
    
    id = Column(Integer, primary_key = True, index = True)
    # index = True creates a database index that speeds up searching anf retrieving records from that column
    
    username = Column(String, unique = True, nullable = False)
    
    password = Column(String, nullable = False)
    
    role = Column(String, nullable = False)
    
    patient_name = Column(String, nullable = False)
    
    age = Column(Integer)
    
    gender = Column(String)
    
    blood_group = Column(String)
    
    mobile = Column(String)
    
    email = Column(String)