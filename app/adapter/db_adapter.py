

import motor.motor_asyncio
client = motor.motor_asyncio.AsyncIOMotorClient("mongodb+srv://samba:aaa111BC@cluster0.vrv75vm.mongodb.net/?appName=Cluster0")


db = client.timbangan
class Connection:
    def __init__(self):
        self.unit= db.get_collection("units")
        self.pencacahan = db.get_collection("pencacahan")
        self.config = {}
        

       


connection = Connection()