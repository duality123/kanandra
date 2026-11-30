from app.adapter.db_adapter import db
from app.utils.essential import make_pagination
from bson import json_util
from bson import ObjectId
import json
import os
import random
from bson import json_util
import datetime
class DashboardService:

    @staticmethod
    async def get():
        unit = await db.unit.count_documents({})
        pencacahan = await db.pencacahan.count_documents({})

        pencacahan_cocok = await db.pencacahan.count_documents({
            "berat_cocok": True
        })

        pencacahan_tidak_cocok = await db.pencacahan.count_documents({
            "berat_cocok": False
        })

        return {
            "units": unit,
            "pencacahan": pencacahan,
            "pencacahan_cocok": pencacahan_cocok,
            "pencacahan_tidak_cocok": pencacahan_tidak_cocok,
        }

    @staticmethod
    async def get():
        unit = await db.unit.count_documents({})
        pencacahan = await db.pencacahan.count_documents({})

        pencacahan_cocok = await db.pencacahan.count_documents({
            "berat_cocok": True
        })

        pencacahan_tidak_cocok = await db.pencacahan.count_documents({
            "berat_cocok": False
        })

        return {
            "unit": unit,
            "pencacahan": pencacahan,
            "pencacahan_cocok": pencacahan_cocok,
            "pencacahan_tidak_cocok": pencacahan_tidak_cocok,
        }