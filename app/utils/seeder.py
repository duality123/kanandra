import pymongo
import json
from essential import hash_password
from bson import json_util

import asyncio
myclient = pymongo.MongoClient("mongodb+srv://samba:aaa111BC@cluster0.vrv75vm.mongodb.net/?appName=Cluster0")
dblist = myclient.list_database_names()
print(dblist)

if 'portoweb' in dblist:
    myclient.drop_database('portoweb')

mydb = myclient["portoweb"]
users = mydb["users"]
async def main():
    password = await hash_password("samba")

    users.insert_one({
        "username": "samba",
        "password": password
    })

asyncio.run(main())
