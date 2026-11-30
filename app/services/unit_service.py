from pathlib import Path
from io import BytesIO

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment

from fastapi import UploadFile

from app.services.pencacahan_service import PencacahanService
from app.adapter.db_adapter import db

from app.utils.essential import (
    make_pagination,
    generate_ean13_barcode,
)

from bson import ObjectId
from bson.errors import InvalidId

import datetime
import uuid

from app.adapter.config import (
    BARCODES_DIR,
    FOTOS_DIR,
)

# =========================================================
# QR CODE 2D
# =========================================================

from qrcode import QRCode
from qrcode.constants import ERROR_CORRECT_M


class UnitService:

    # =========================================================
    # EXPORT DATA UNIT KE EXCEL
    # =========================================================

    @staticmethod
    async def export_excel(search=""):

        # -----------------------------------------------------
        # SEARCH QUERY
        # -----------------------------------------------------

        search_query = {}

        if search:

            search_query = {
                "$or": [
                    {
                        "barcode": {
                            "$regex": search,
                            "$options": "i"
                        }
                    }
                ]
            }

        # -----------------------------------------------------
        # GET SEMUA DATA
        # -----------------------------------------------------

        cursor = (
            db.unit
            .find(search_query)
            .sort("updatedAt", -1)
        )

        # -----------------------------------------------------
        # BUAT WORKBOOK
        # -----------------------------------------------------

        workbook = Workbook()

        worksheet = workbook.active

        worksheet.title = "Data Unit"

        # -----------------------------------------------------
        # HEADER
        # -----------------------------------------------------

        headers = [
            "No",
            "Berat",
            "Barcode",
            "Foto",
            "Dibuat",
            "Diubah",
        ]

        worksheet.append(headers)

        # -----------------------------------------------------
        # STYLE HEADER
        # -----------------------------------------------------

        for cell in worksheet[1]:

            cell.font = Font(
                bold=True
            )

            cell.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

        # -----------------------------------------------------
        # DATA
        # -----------------------------------------------------

        no = 1

        async for item in cursor:

            created_at = item.get(
                "createdAt",
                ""
            )

            updated_at = item.get(
                "updatedAt",
                ""
            )

            foto = item.get(
                "foto",
                ""
            )

            # -------------------------------------------------
            # Normalisasi URL foto
            # -------------------------------------------------

            if foto:

                foto = str(
                    foto
                ).replace(
                    "\\",
                    "/"
                )

                if foto.startswith(
                    "/app/media/"
                ):

                    foto = foto.replace(
                        "/app/media/",
                        "/media/",
                        1
                    )

                elif foto.startswith(
                    "app/media/"
                ):

                    foto = foto.replace(
                        "app/media/",
                        "media/",
                        1
                    )

            # -------------------------------------------------
            # Append data
            # -------------------------------------------------

            worksheet.append(
                [
                    no,
                    item.get(
                        "berat",
                        ""
                    ),
                    item.get(
                        "barcode",
                        ""
                    ),
                    foto,
                    created_at,
                    updated_at,
                ]
            )

            no += 1

        # -----------------------------------------------------
        # ALIGNMENT
        # -----------------------------------------------------

        for row in worksheet.iter_rows():

            for cell in row:

                cell.alignment = Alignment(
                    vertical="center"
                )

        # -----------------------------------------------------
        # COLUMN WIDTH
        # -----------------------------------------------------

        worksheet.column_dimensions["A"].width = 8
        worksheet.column_dimensions["B"].width = 15
        worksheet.column_dimensions["C"].width = 25
        worksheet.column_dimensions["D"].width = 45
        worksheet.column_dimensions["E"].width = 30
        worksheet.column_dimensions["F"].width = 30

        # -----------------------------------------------------
        # FREEZE HEADER
        # -----------------------------------------------------

        worksheet.freeze_panes = "A2"

        # -----------------------------------------------------
        # AUTO FILTER
        # -----------------------------------------------------

        if worksheet.max_row >= 1:

            worksheet.auto_filter.ref = (
                worksheet.dimensions
            )

        # -----------------------------------------------------
        # SAVE KE MEMORY
        # -----------------------------------------------------

        output = BytesIO()

        workbook.save(
            output
        )

        output.seek(0)

        return output

    # =========================================================
    # GET LIST UNIT
    # =========================================================

    @staticmethod
    async def get(
        page,
        limit=10,
        search=""
    ):

        offset = (
            int(page) - 1
        ) * int(limit)

        # -----------------------------------------------------
        # SEARCH
        # -----------------------------------------------------

        search_query = {}

        if search:

            search_query = {
                "$or": [
                    {
                        "barcode": {
                            "$regex": search,
                            "$options": "i"
                        }
                    }
                ]
            }

        # -----------------------------------------------------
        # GET DATA
        # -----------------------------------------------------

        cursor = (
            db.unit
            .find(search_query)
            .sort(
                "updatedAt",
                -1
            )
            .skip(offset)
            .limit(int(limit))
        )

        list_data = []

        async for item in cursor:

            item["id"] = str(
                item["_id"]
            )

            del item["_id"]

            list_data.append(
                item
            )

        # -----------------------------------------------------
        # TOTAL
        # -----------------------------------------------------

        total = await db.unit.count_documents(
            search_query
        )

        # -----------------------------------------------------
        # PAGINATION
        # -----------------------------------------------------

        pagination = await make_pagination(
            total,
            page,
            limit=int(limit)
        )

        return {
            "data": list_data,
            "pagination": pagination,
            "total": total,
        }

    # =========================================================
    # GET LIST PENCACAHAN
    # =========================================================

    @staticmethod
    async def get_pencacahan_list(
        page=1,
        limit=10,
        search="",
        unit_barcode=""
    ):

        # =====================================================
        # PAGINATION
        # =====================================================

        page = int(page)

        limit = int(limit)

        offset = (
            page - 1
        ) * limit

        # =====================================================
        # SEARCH QUERY
        # =====================================================

        search_query = {}

        if search:

            search_query["$or"] = [

                {
                    "barcode": {
                        "$regex": search,
                        "$options": "i"
                    }
                }

            ]

        # =====================================================
        # FILTER UNIT BARCODE
        # EXACT MATCH
        # =====================================================

        if unit_barcode:

            search_query[
                "unit_barcode"
            ] = unit_barcode

        # =====================================================
        # GET DATA
        # =====================================================

        cursor = (
            db.pencacahan
            .find(search_query)
            .sort(
                "updatedAt",
                -1
            )
            .skip(offset)
            .limit(limit)
        )

        list_data = []

        async for item in cursor:

            serialized_item = (
                PencacahanService
                ._serialize_doc(item)
            )

            if "_id" in serialized_item:

                serialized_item["id"] = (
                    serialized_item.pop(
                        "_id"
                    )
                )

            list_data.append(
                serialized_item
            )

        # =====================================================
        # TOTAL DATA
        # =====================================================

        total = await db.pencacahan.count_documents(
            search_query
        )

        # =====================================================
        # TOTAL BERAT
        # =====================================================

        total_berat = 0

        if unit_barcode:

            berat_pipeline = [

                {
                    "$match": {
                        "unit_barcode": unit_barcode
                    }
                },

                {
                    "$group": {

                        "_id": None,

                        "total_berat": {

                            "$sum": {

                                "$convert": {

                                    "input": "$berat",

                                    "to": "double",

                                    "onError": 0,

                                    "onNull": 0

                                }

                            }

                        }

                    }

                }

            ]

            berat_result = (
                await db.pencacahan
                .aggregate(
                    berat_pipeline
                )
                .to_list(
                    length=1
                )
            )

            if berat_result:

                total_berat = (
                    berat_result[0]
                    .get(
                        "total_berat",
                        0
                    )
                )

        # =====================================================
        # PAGINATION
        # =====================================================

        pagination = await make_pagination(
            total,
            page,
            limit=limit
        )

        # =====================================================
        # GET UNIT
        # =====================================================

        unit = None

        if unit_barcode:

            try:

                unit = await db.unit.find_one(
                    {
                        "barcode": unit_barcode
                    }
                )

            except InvalidId:

                return None

            except Exception:

                return None

        # =====================================================
        # BERAT UNIT
        # =====================================================

        berat_unit = None

        if unit:

            berat_unit = unit.get(
                "berat"
            )

        # =====================================================
        # RESPONSE
        # =====================================================

        return {

            "data": list_data,

            "pagination": pagination,

            "berat_unit": berat_unit,

            "total": total,

            "total_berat": total_berat,

        }

    # =========================================================
    # GET ONE
    # =========================================================

    @staticmethod
    async def get_one(id):

        try:

            data = await db.unit.find_one(
                {
                    "_id": ObjectId(id)
                }
            )

        except InvalidId:

            return None

        except Exception:

            return None

        if not data:

            return None

        return {

            "id": str(
                data["_id"]
            ),

            "berat": data.get(
                "berat"
            ),

            "barcode": data.get(
                "barcode"
            ),

            "barcode_image": data.get(
                "barcode_image"
            ),

            "foto": data.get(
                "foto"
            ),

            "createdAt": data.get(
                "createdAt"
            ),

            "updatedAt": data.get(
                "updatedAt"
            ),

        }

    # =========================================================
    # CREATE UNIT
    # =========================================================

    @staticmethod
    async def post(berat):

        # =====================================================
        # GENERATE UNIQUE ID
        #
        # Nilai tetap EAN-13 agar kompatibel dengan
        # barcode/unit yang sudah ada.
        #
        # Tetapi bentuk gambarnya sekarang QR Code 2D.
        # =====================================================

        barcode_value = generate_ean13_barcode(
            prefix="899"
        )

        # -----------------------------------------------------
        # Pastikan tidak duplicate
        # -----------------------------------------------------

        while await db.unit.find_one(
            {
                "barcode": barcode_value
            }
        ):

            barcode_value = (
                generate_ean13_barcode(
                    prefix="899"
                )
            )

        # =====================================================
        # TIMESTAMP
        # =====================================================

        now = datetime.datetime.now(
            datetime.timezone.utc
        ).isoformat()

        # =====================================================
        # PASTIKAN FOLDER BARCODE ADA
        # =====================================================

        BARCODES_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        # =====================================================
        # FILE QR CODE
        # =====================================================

        barcode_filename = (
            BARCODES_DIR
            / f"{barcode_value}.png"
        )

        # =====================================================
        # GENERATE QR CODE 2D
        # =====================================================

        qr = QRCode(

            version=None,

            error_correction=(
                ERROR_CORRECT_M
            ),

            box_size=10,

            border=4,

        )

        # -----------------------------------------------------
        # Isi QR
        # -----------------------------------------------------

        qr.add_data(
            barcode_value
        )

        # -----------------------------------------------------
        # Generate
        # -----------------------------------------------------

        qr.make(
            fit=True
        )

        # -----------------------------------------------------
        # Buat image
        # -----------------------------------------------------

        qr_image = qr.make_image()

        # -----------------------------------------------------
        # Save PNG
        # -----------------------------------------------------

        qr_image.save(
            barcode_filename
        )

        print(
            "Generated QR Code 2D:",
            barcode_filename
        )

        # =====================================================
        # URL QR CODE
        # =====================================================

        barcode_image_url = (
            "/media/barcodes/"
            + barcode_filename.name
        )

        # =====================================================
        # MONGODB DATA
        # =====================================================

        data = {

            "berat": berat,

            "barcode": barcode_value,

            "barcode_image": barcode_image_url,

            "foto": None,

            "createdAt": now,

            "updatedAt": now,

        }

        # =====================================================
        # INSERT
        # =====================================================

        result = await db.unit.insert_one(
            data
        )

        # =====================================================
        # RESPONSE
        # =====================================================

        data["id"] = str(
            result.inserted_id
        )

        data.pop(
            "_id",
            None
        )

        return data

    # =========================================================
    # UPDATE UNIT / UPLOAD FOTO
    # =========================================================

    @staticmethod
    async def put(
        id: str,
        berat: float | None = None,
        foto: UploadFile | None = None
    ):

        # =====================================================
        # VALIDATE OBJECT ID
        # =====================================================

        try:

            data_id = ObjectId(
                id
            )

        except InvalidId:

            return None

        # =====================================================
        # GET OLD DATA
        # =====================================================

        old_docs = await db.unit.find_one(
            {
                "_id": data_id
            }
        )

        if not old_docs:

            return None

        # =====================================================
        # TIMESTAMP
        # =====================================================

        now = datetime.datetime.now(
            datetime.timezone.utc
        ).isoformat()

        update_data = {

            "updatedAt": now

        }

        # =====================================================
        # UPDATE BERAT
        # =====================================================

        if berat is not None:

            update_data[
                "berat"
            ] = berat

        # =====================================================
        # UPLOAD FOTO
        # =====================================================

        if (
            foto is not None
            and foto.filename
        ):

            extension = Path(
                foto.filename
            ).suffix.lower()

            # -------------------------------------------------
            # Default extension
            # -------------------------------------------------

            if not extension:

                extension = ".png"

            # -------------------------------------------------
            # Generate filename
            # -------------------------------------------------

            filename = (
                f"{uuid.uuid4().hex}"
                f"{extension}"
            )

            # -------------------------------------------------
            # File path
            # -------------------------------------------------

            file_path = (
                FOTOS_DIR
                / filename
            )

            # -------------------------------------------------
            # Pastikan directory tersedia
            # -------------------------------------------------

            FOTOS_DIR.mkdir(
                parents=True,
                exist_ok=True
            )

            # -------------------------------------------------
            # Read file
            # -------------------------------------------------

            content = await foto.read()

            # -------------------------------------------------
            # Save
            # -------------------------------------------------

            file_path.write_bytes(
                content
            )

            # =================================================
            # DELETE FOTO LAMA
            # =================================================

            old_foto = old_docs.get(
                "foto"
            )

            if old_foto:

                old_path = Path(
                    old_foto.lstrip("/")
                )

                if (
                    old_path.exists()
                    and old_path.is_file()
                ):

                    try:

                        old_path.unlink()

                    except OSError:

                        pass

            # =================================================
            # SAVE URL FOTO
            # =================================================

            update_data["foto"] = (
                f"/media/fotos/{filename}"
            )

        # =====================================================
        # UPDATE MONGODB
        # =====================================================

        await db.unit.update_one(

            {
                "_id": data_id
            },

            {
                "$set": update_data
            }

        )

        # =====================================================
        # GET UPDATED DATA
        # =====================================================

        updated = await db.unit.find_one(
            {
                "_id": data_id
            }
        )

        if not updated:

            return None

        updated["id"] = str(
            updated["_id"]
        )

        updated.pop(
            "_id",
            None
        )

        return updated

    # =========================================================
    # DELETE
    # =========================================================

    @staticmethod
    async def delete(id):

        # =====================================================
        # VALIDATE OBJECT ID
        # =====================================================

        try:

            data_id = ObjectId(
                id
            )

        except InvalidId:

            return {
                "success": False
            }

        # =====================================================
        # GET DATA
        # =====================================================

        old_docs = await db.unit.find_one(
            {
                "_id": data_id
            }
        )

        if not old_docs:

            return {
                "success": False
            }

        # =====================================================
        # DELETE QR CODE IMAGE
        # =====================================================

        barcode_image = old_docs.get(
            "barcode_image"
        )

        if barcode_image:

            barcode_path = Path(
                barcode_image.lstrip("/")
            )

            if (
                barcode_path.exists()
                and barcode_path.is_file()
            ):

                try:

                    barcode_path.unlink()

                except OSError:

                    pass

        # =====================================================
        # DELETE FOTO
        # =====================================================

        foto = old_docs.get(
            "foto"
        )

        if foto:

            foto_path = Path(
                foto.lstrip("/")
            )

            if (
                foto_path.exists()
                and foto_path.is_file()
            ):

                try:

                    foto_path.unlink()

                except OSError:

                    pass

        # =====================================================
        # DELETE MONGODB
        # =====================================================

        await db.unit.delete_one(
            {
                "_id": data_id
            }
        )

        # =====================================================
        # RESPONSE
        # =====================================================

        return {
            "success": True
        }