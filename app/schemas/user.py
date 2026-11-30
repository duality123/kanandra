from pydantic import BaseModel
from typing import List
from datetime import datetime
from bson import ObjectId
from typing import Optional
import json
from bson import json_util
from app.utils.exceptions import GlobalInputException
from app.utils.essential import create_time_format,make_pagination,check_password
from app.adapter.db_adapter import db
class TokenSchema(BaseModel):
    token:str
class ProfilUpdateSchema(BaseModel):
    id:str
    username:str
    old_password:str
    password:str

class LoginSchema(BaseModel):
    username:str
    password:str

        
class PaginationSchema(BaseModel):
    next:int  |None = None
    prev:int  |None = None
    nums:List[int] = []

class DetailUserSchema(BaseModel):
    id:str
    username:str

class VerifyTokenSchema(BaseModel):
    success:bool

class UserCreateSchema(BaseModel):
    username:str
    password:str

class UserUpdateSchema(BaseModel):
    id:str
    username:str
    password:str 

class UserSchema(BaseModel):
    id:str
    username:str
class TokenValidation(BaseModel):
    success:bool

class GetListUsersDataSchema(BaseModel):
    data: List[UserSchema]
    total:int
    pagination:PaginationSchema
class UserDeleteSchema(BaseModel):
    success:bool

class UserValidation():
    def __init__(self):
        self.errors= dict()

    async def username_validate(self,v):
        if len(v) <= 0:
            self.errors['username']="Field wajib diisi"
        return v

    
    async def password_update_validate(self,v):
        if len(v) != 0 and len(v)<=10:
            self.errors['password']="Field wajib diisi minim 10 karakter !"
        return v
    async def password_create_validate(self,v):
        if len(v) <=0 :
            self.errors['password']="Field wajib diisi minim 10 karakter !"
        return v       
    async def username_create_validate(self,v):
        if len(v) <= 0:
            self.errors['username']="Field wajib diisi"
        get_one =await db.users.find_one({"username":v})
        print(get_one==None)
        if get_one !=None :
            self.errors['username']="Project id tersebut sudah diambil!"
        return v
    
    
    async def username_update_validate(self,v,id):
        if len(v) <= 0:
            self.errors['username']="Field wajib diisi"
        get_one =await db.users.find_one({"username":v})
        print(get_one)
        if get_one != None:
            if json.loads(json_util.dumps(get_one))['_id']['$oid']!= id:
                self.errors['username']="Project id tersebut sudah diambil!"
        return v
  
    async def validate_update(self,name,username,password,id,roles):
        await self.name_validate(name)
        await self.username_update_validate(username,id)
        await self.password_update_validate(password)
        await self.roles_validate(roles)
        
        if len(self.errors) != 0:
            errors = self.errors
            self.errors={}
            raise GlobalInputException(errors)


    async def roles_validate(self,v):
        if len(v) <= 0:
            self.errors['roles']="Field wajib diisi"
        return v
    
    async def validate_create(self,name,username,password,roles):
        await self.name_validate(name)
        await self.username_create_validate(username)
        await self.password_create_validate(password)
        await self.roles_validate(roles)
        
        if len(self.errors) != 0:
            errors = self.errors
            self.errors={}
            raise GlobalInputException(errors)
        
class LoginValidation():
    def __init__(self):
        self.errors= dict()

    async def username_validate(self,v,pw):
    
        if len(v) <= 0:
            self.errors['username']="Field wajib diisi"
        user =await db.users.find_one({"username":v})
        user = json.loads(json_util.dumps(user))
        if user == None or await check_password(pw, user['password'])==False:
            self.errors['username']="Username / Password salah !"

        return v
    
    async def password_validate(self,v):
        if len(v) <= 0:
            self.errors['password']="Field wajib diisi"
        return v

    async def validate_login(self,username,password):
        await self.password_validate(password)
        await self.username_validate(username,password)
        
        if len(self.errors) != 0:
            errors = self.errors
            self.errors={}
            raise GlobalInputException(errors)
        
class ProfilValidation():
    def __init__(self):
        self.errors= dict()

    async def old_password_validate(self,v,pw):
    
        if len(v) <= 0:
            self.errors['old_password']="Field wajib diisi"
        user =await db.users.find_one({"_id":ObjectId(v)})
        user = json.loads(json_util.dumps(user))
        if user == None or await check_password(pw, user['password'])==False:
            self.errors['old_password']=" Password lama salah !"

        return v

    async def username_validate(self,v,username):
    
        if len(v) <= 0:
            self.errors['username']="Field wajib diisi"
        user =await db.users.find_one({"username":username})
        user = json.loads(json_util.dumps(user))
        print("dan")
        print(v)
        if user != None:
            if user['_id']['$oid'] != v:
                self.errors['username']="Username already taken !"

        return v    
    async def password_validate(self,v):
        if len(v) > 0 and len(v) < 8:
                self.errors['password']="Field wajib diisi 8 karakter"
        return v

    async def validate_profil(self,id,old_password,password,name,username):
        await self.old_password_validate(id,old_password)
        await self.password_validate(password)
        await self.username_validate(id,username=username)
        
        if len(self.errors) != 0:
            errors = self.errors
            self.errors={}
            raise GlobalInputException(errors)
        
user_validation = UserValidation()
profil_validation = ProfilValidation()
login_validator=LoginValidation()