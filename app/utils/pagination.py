import datetime
import math
import bcrypt
import cv2
import requests
import numpy as np
import os
from ultralytics import YOLO
import numpy as np
import torch
import asyncio
from typing import AsyncGenerator
# Load a pretrained YOLO model (recommended for training)
from app.utils.websocket_adapter import ws_manager_fish
async def create_time_format(date):
    date = date.split("-")
    if (date[1][0] == '0'):
        date[1] = date[1][1]
    
    if (date[2][0] == '0'):
        date[2] = date[2][1]
    
    return datetime.datetime(int(date[0]),int(date[1]),int(date[2]),0,0)

async def hash_password(pw):
    pw = pw.encode('utf-8') 
    salt = bcrypt.gensalt() 
    crypted = bcrypt.hashpw(pw, salt)
    string_crypted = str(crypted)
    string_crypted = string_crypted.replace("b'","")
    string_crypted  = string_crypted.replace("'","")
    return string_crypted
 
async def check_password(pw_input,actual):
    pw_input = pw_input.encode('utf-8') 
    actual_bytes = bytes(actual, 'utf-8')
    result = bcrypt.checkpw(pw_input,actual_bytes)
    print(result)
    return result  

async def make_pagination(total,page,limit):
    print(math.ceil(total / int(page)))
    pagination = dict()
    pagination['next'] = int(page) + 1 if int(page) + 1 <= math.ceil(total / limit) else None
    print(pagination['next'])
    pagination['prev'] = int(page) - 1 if int(page) - 1 > 0 else None
    pagination['nums'] = []
    start_page = int(page) 

    if int(page) % 10 == 1:
        start_page = int(page) 

    elif int(page) % 10== 0:
        start_page = int(page) - limit+1

    else:
        start_page = int(page)-(int(page) % 10) + 1
    max = math.ceil(total / limit)
    index =0
    for i in range(start_page,start_page+limit):
        if i > max or len(pagination['nums'])>10:
            break
        index = index +1
        pagination['nums'].append(int(i))
    return pagination