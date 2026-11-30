from pathlib import Path
import uuid
import datetime

from fastapi import UploadFile
from bson import ObjectId
from bson.errors import InvalidId

from app.adapter.db_adapter import db
from app.adapter.config import BARCODES_DIR, FOTOS_DIR
from app.utils.essential import (
    make_pagination,
    generate_barcode_image,
    generate_ean13_barcode,
)


class PencacahanService:

    # ============================================================
    # SERIALIZE VALUE
    # ============================================================

    @staticmethod
    def _serialize_value(value):

        # --------------------------------------------------------
        # ObjectId
        # --------------------------------------------------------

        if isinstance(value, ObjectId):

            return str(value)

        # --------------------------------------------------------
        # datetime
        # --------------------------------------------------------

        if isinstance(
            value,
            (
                datetime.datetime,
                datetime.date,
            )
        ):

            return value.isoformat()

        # --------------------------------------------------------
        # dict
        # --------------------------------------------------------

        if isinstance(value, dict):

            return {
                str(key):
                    PencacahanService._serialize_value(item)
                for key, item in value.items()
            }

        # --------------------------------------------------------
        # list / tuple
        # --------------------------------------------------------

        if isinstance(
            value,
            (list, tuple)
        ):

            return [
                PencacahanService._serialize_value(item)
                for item in value
            ]

        # --------------------------------------------------------
        # default
        # --------------------------------------------------------

        return value

    # ============================================================
    # SERIALIZE DOCUMENT
    # ============================================================

    @staticmethod
    def _serialize_doc(doc):

        if not doc:

            return None

        return PencacahanService._serialize_value(doc)

    # ============================================================
    # BUILD BARCODE IMAGE URL
    #
    # TIDAK BASE64
    #
    # Hasil:
    # /media/barcodes/filename.png
    #
    # ============================================================

    @staticmethod
    def _get_barcode_image_url(
        barcode_value: str
    ):

        if not barcode_value:

            return None

        barcode_value = str(
            barcode_value
        ).strip()

        if not barcode_value:

            return None

        # --------------------------------------------------------
        # Cari file barcode
        # --------------------------------------------------------

        possible_files = [

            BARCODES_DIR / f"{barcode_value}.png",

            BARCODES_DIR / f"{barcode_value}.jpg",

            BARCODES_DIR / f"{barcode_value}.jpeg",

        ]

        barcode_file = None

        for file_path in possible_files:

            if file_path.exists():

                barcode_file = file_path

                break

        # --------------------------------------------------------
        # Kalau file ditemukan
        # --------------------------------------------------------

        if barcode_file:

            return (
                "/media/barcodes/"
                + barcode_file.name
            )

        # --------------------------------------------------------
        # Kalau tidak ditemukan
        #
        # Tetap return URL berdasarkan nama barcode.
        #
        # Ini berguna apabila generate_barcode_image()
        # menyimpan file dengan nama barcode tersebut.
        # --------------------------------------------------------

        return (
            "/media/barcodes/"
            f"barcode_{barcode_value}.png"
        )

    # ============================================================
    # BUILD RESPONSE
    # ============================================================

    @staticmethod
    def _build_response(
        pencacahan,
        unit_barcode=None,
        include_barcode_image=True
    ):

        if not pencacahan:

            return None

        data = (
            PencacahanService._serialize_doc(
                pencacahan
            )
        )

        # --------------------------------------------------------
        # Pastikan ID
        # --------------------------------------------------------

        if "_id" in data:

            data["id"] = str(
                data["_id"]
            )

            del data["_id"]

        elif pencacahan.get("_id"):

            data["id"] = str(
                pencacahan["_id"]
            )

        # --------------------------------------------------------
        # Unit ID
        # --------------------------------------------------------



        # --------------------------------------------------------
        # Unit
        # --------------------------------------------------------
        data["unit_barcode"] = unit_barcode

        # --------------------------------------------------------
        # BARCODE IMAGE
        #
        # TIDAK BASE64
        # Hanya URL/path
        # --------------------------------------------------------

        barcode_value = (
            pencacahan.get("barcode")
        )

        if (
            include_barcode_image
            and barcode_value
        ):

            data["barcode_image"] = (
                PencacahanService
                ._get_barcode_image_url(
                    str(barcode_value)
                )
            )

        else:

            data["barcode_image"] = None

        return data

    # ============================================================
    # FIND UNIT
    # ============================================================

    @staticmethod
    async def _get_unit_by_id(
        unit_id
    ):

        if not unit_id:

            return None

        try:

            unit_oid = (
                unit_id
                if isinstance(
                    unit_id,
                    ObjectId
                )
                else ObjectId(
                    str(unit_id)
                )
            )

        except (
            InvalidId,
            TypeError
        ):

            return None

        return await db.unit.find_one(
            {
                "_id": unit_oid
            }
        )

    # ============================================================
    # GET LIST
    # ============================================================
    @staticmethod
    async def get(
        page=1,
        limit=10,
        search=""
    ):

        offset = (int(page) - 1) * int(limit)

        search_query = {}
        if search:
            search_query = {
                "$or": [
                    {
                        "barcode": {
                            "$regex": search,
                            "$options": "i"
                        }
                    },
                    {
                        "unit_barcode": {
                            "$regex": search,
                            "$options": "i"
                        }
                    }
                ]
            }
        cursor = (
            db.pencacahan
            .find(search_query)
            .sort("updatedAt", -1)
            .skip(offset)
            .limit(int(limit))
        )

        list_data = []



        async for item in cursor:
            serialized_item = PencacahanService._serialize_doc(item)
            if "_id" in serialized_item:
                serialized_item["id"] = serialized_item.pop("_id")
            list_data.append(serialized_item)

        total = await db.pencacahan.count_documents(
            search_query
        )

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

    # ============================================================
    # GET UNIT BY BARCODE
    # ============================================================

    @staticmethod
    async def get_unit_by_barcode(
        barcode
    ):

        barcode = str(
            barcode or ""
        ).strip()

        if not barcode:

            return None

        unit = await db.unit.find_one(
            {
                "barcode": {
                    "$regex": (
                        f"^{barcode}$"
                    ),
                    "$options": "i"
                }
            }
        )

        if not unit:

            return None

        print(
            "UNIT:",
            unit
        )

        return (
            PencacahanService
            ._serialize_doc(
                unit
            )
        )

    # ============================================================
    # GET ONE
    # ============================================================

    @staticmethod
    async def get_one(
        id,
        include_barcode_image=True
    ):

        try:

            doc_id = ObjectId(
                str(id)
            )

        except (
            InvalidId,
            TypeError
        ):

            return None

        data = await db.pencacahan.find_one(
            {
                "_id": doc_id
            }
        )

        if not data:

            return None
        unit_barcode = data["unit_barcode"]
        # --------------------------------------------------------
        # UNIT
        # --------------------------------------------------------

        # --------------------------------------------------------
        # RESPONSE
        # --------------------------------------------------------

        return (
            PencacahanService
            ._build_response(
                data,
                unit_barcode=unit_barcode,
                include_barcode_image=
                    include_barcode_image
            )
        )

    # ============================================================
    # CREATE PENCACAHAN
    #
    # FOTO TIDAK DISIMPAN DI SINI
    #
    # POST
    #   ↓
    # CREATE
    #   ↓
    # BARCODE IMAGE URL
    #   ↓
    # UPLOAD FOTO
    #
    # ============================================================

    @staticmethod
    async def post(
        unit_barcode: str,
        berat: float
    ):

        # --------------------------------------------------------
        # VALIDATE UNIT BARCODE
        # --------------------------------------------------------

        unit_barcode = (
            unit_barcode or ""
        ).strip()

        if not unit_barcode:

            raise ValueError(
                "Unit barcode wajib diisi."
            )

        # --------------------------------------------------------
        # FIND UNIT
        # EXACT MATCH
        # --------------------------------------------------------

        unit = await db.unit.find_one(
            {
                "barcode": unit_barcode
            }
        )

        if not unit:

            raise ValueError(
                "Unit dengan barcode tersebut tidak ditemukan."
            )

        # --------------------------------------------------------
        # VALIDATE BERAT
        # --------------------------------------------------------

        try:

            target_berat = float(
                berat
            )

        except (
            TypeError,
            ValueError
        ):

            raise ValueError(
                "Berat pencacahan tidak valid."
            )

        if target_berat < 0:

            raise ValueError(
                "Berat pencacahan tidak boleh negatif."
            )

        # --------------------------------------------------------
        # GENERATE BARCODE NUMBER
        #
        # Nomor tetap menggunakan EAN-13.
        # Tetapi IMAGE yang dibuat adalah QR Code 2D.
        # --------------------------------------------------------

        barcode_value = (
            generate_ean13_barcode(
                prefix="899"
            )
        )

        while await db.pencacahan.find_one(
            {
                "barcode": barcode_value
            }
        ):

            barcode_value = (
                generate_ean13_barcode(
                    prefix="899"
                )
            )

        # --------------------------------------------------------
        # BERAT COCOK
        # --------------------------------------------------------

        berat_unit = unit.get(
            "berat"
        )

        berat_cocok = False

        if berat_unit is not None:

            try:

                berat_cocok = (
                    float(target_berat)
                    ==
                    float(berat_unit)
                )

            except (
                TypeError,
                ValueError
            ):

                berat_cocok = False

        # --------------------------------------------------------
        # DATE
        # --------------------------------------------------------

        now = datetime.datetime.now(
            datetime.timezone.utc
        )

        now_iso = now.isoformat()

        # --------------------------------------------------------
        # GENERATE QR CODE 2D
        # --------------------------------------------------------

        from qrcode import QRCode
        from qrcode.constants import ERROR_CORRECT_M

        barcode_filename = (
            Path(BARCODES_DIR)
            / f"{barcode_value}.png"
        )

        qr = QRCode(
            version=None,
            error_correction=ERROR_CORRECT_M,
            box_size=10,
            border=4,
        )

        # Data yang disimpan di QR
        qr.add_data(
            barcode_value
        )

        qr.make(
            fit=True
        )

        qr_image = qr.make_image()

        qr_image.save(
            barcode_filename
        )

        print(
            "Generated QR Code file:",
            barcode_filename
        )

        # --------------------------------------------------------
        # NORMALISASI
        # --------------------------------------------------------

        barcode_filename = str(
            barcode_filename
        ).replace(
            "\\",
            "/"
        )

        # --------------------------------------------------------
        # BARCODE IMAGE URL
        # --------------------------------------------------------

        barcode_image_url = (
            "/media/barcodes/"
            + Path(
                barcode_filename
            ).name
        )

        # --------------------------------------------------------
        # PAYLOAD
        # --------------------------------------------------------

        payload = {

            "berat":
                target_berat,

            "unit_barcode":
                unit_barcode,

            "barcode_image":
                barcode_image_url,

            "foto":
                None,

            "barcode":
                barcode_value,

            "berat_cocok":
                berat_cocok,

            "createdAt":
                now_iso,

            "updatedAt":
                now_iso
        }

        # --------------------------------------------------------
        # INSERT
        # --------------------------------------------------------

        result = await db.pencacahan.insert_one(
            payload
        )

        # --------------------------------------------------------
        # GET CREATED DOCUMENT
        # --------------------------------------------------------

        created_doc = await db.pencacahan.find_one(
            {
                "_id":
                    result.inserted_id
            }
        )

        if not created_doc:

            raise ValueError(
                "Pencacahan berhasil dibuat tetapi "
                "data tidak dapat dibaca kembali."
            )

        # --------------------------------------------------------
        # RESPONSE
        # --------------------------------------------------------

        print(
            "Created pencacahan:",
            created_doc
        )

        response = (
            PencacahanService
            ._build_response(
                created_doc,
                unit_barcode=unit_barcode,
                include_barcode_image=True
            )
        )

        print(
            "Pencacahan response:",
            response
        )

        return response


        # ============================================================
        # UPDATE FOTO
        # ============================================================

        @staticmethod
        async def update_foto(
            id: str,
            foto: UploadFile
        ):

            # --------------------------------------------------------
            # VALIDATE ID
            # --------------------------------------------------------

            try:

                doc_id = ObjectId(
                    str(id)
                )

            except (
                InvalidId,
                TypeError
            ):

                raise ValueError(
                    "ID pencacahan tidak valid."
                )

            # --------------------------------------------------------
            # FIND EXISTING
            # --------------------------------------------------------

            existing = await db.pencacahan.find_one(
                {
                    "_id": doc_id
                }
            )

            if not existing:

                raise ValueError(
                    "Pencacahan tidak ditemukan."
                )

            # --------------------------------------------------------
            # VALIDATE FILE
            # --------------------------------------------------------

            if foto is None:

                raise ValueError(
                    "Foto wajib dipilih."
                )

            if not foto.filename:

                raise ValueError(
                    "File foto tidak valid."
                )

            content_type = (
                foto.content_type
                or ""
            )

            if not content_type.startswith(
                "image/"
            ):

                raise ValueError(
                    "File harus berupa gambar."
                )

            # --------------------------------------------------------
            # MAX SIZE 10 MB
            # --------------------------------------------------------

            content = await foto.read()

            max_size = (
                10 * 1024 * 1024
            )

            if len(content) > max_size:

                raise ValueError(
                    "Ukuran foto maksimal 10 MB."
                )

            if not content:

                raise ValueError(
                    "File foto kosong."
                )

            # --------------------------------------------------------
            # EXTENSION
            # --------------------------------------------------------

            ext = (
                Path(
                    foto.filename
                ).suffix.lower()
            )

            if not ext:

                ext = ".jpg"

            # --------------------------------------------------------
            # FILENAME
            # --------------------------------------------------------

            filename = (
                f"{uuid.uuid4().hex}{ext}"
            )

            # --------------------------------------------------------
            # FILESYSTEM PATH
            # --------------------------------------------------------

            # Contoh:
            # /app/media/fotos/abc123.jpg

            file_path = (
                FOTOS_DIR / filename
            )

            # --------------------------------------------------------
            # FOLDER
            # --------------------------------------------------------

            FOTOS_DIR.mkdir(
                parents=True,
                exist_ok=True
            )

            # --------------------------------------------------------
            # SAVE FILE
            # --------------------------------------------------------

            file_path.write_bytes(
                content
            )

            # --------------------------------------------------------
            # PUBLIC URL PATH
            # --------------------------------------------------------

            # Yang disimpan ke database:
            #
            # /media/fotos/abc123.jpg
            #
            # BUKAN:
            #
            # /app/media/fotos/abc123.jpg

            foto_path = (
                f"/media/fotos/{filename}"
            )

            # --------------------------------------------------------
            # DELETE OLD PHOTO
            # --------------------------------------------------------

            old_foto = existing.get(
                "foto"
            )

            if old_foto:

                old_path = None

                # -----------------------------------------------
                # Kalau database menyimpan:
                # /media/fotos/abc.jpg
                # -----------------------------------------------

                if str(old_foto).startswith(
                    "/media/"
                ):

                    # Ubah URL public menjadi
                    # filesystem path.
                    #
                    # /media/fotos/abc.jpg
                    # ->
                    # /app/media/fotos/abc.jpg
                    #
                    # dengan tetap mengikuti FOTOS_DIR.

                    old_filename = (
                        Path(
                            str(old_foto)
                        ).name
                    )

                    old_path = (
                        FOTOS_DIR / old_filename
                    )

                else:

                    # -------------------------------------------
                    # BACKWARD COMPATIBILITY
                    # -------------------------------------------

                    # Kalau database lama masih berisi:
                    # /app/media/fotos/abc.jpg

                    old_path = Path(
                        str(old_foto).lstrip("/")
                    )


                # -----------------------------------------------
                # DELETE
                # -----------------------------------------------

                if (
                    old_path
                    and old_path.exists()
                    and old_path.is_file()
                ):

                    try:

                        old_path.unlink()

                    except OSError as error:

                        print(
                            "Gagal menghapus foto lama:",
                            error
                        )

            # --------------------------------------------------------
            # UPDATE
            # --------------------------------------------------------

            now_iso = (
                datetime.datetime.now(
                    datetime.timezone.utc
                ).isoformat()
            )

            await db.pencacahan.update_one(

                {
                    "_id": doc_id
                },

                {
                    "$set": {

                        "foto":
                            foto_path,

                        "updatedAt":
                            now_iso

                    }
                }

            )

            # --------------------------------------------------------
            # GET UPDATED
            # --------------------------------------------------------

            updated_doc = (
                await db.pencacahan.find_one(
                    {
                        "_id": doc_id
                    }
                )
            )

            # --------------------------------------------------------
            # RESPONSE
            # --------------------------------------------------------

            return (
                PencacahanService
                ._build_response(
                    updated_doc,
                    include_barcode_image=True
                )
            )

    # ============================================================
    # UPDATE
    # ============================================================
    @staticmethod
    async def put(
        id: str,
        berat: float | None = None,
        foto: UploadFile | None = None
    ):

        # -----------------------------------------------------
        # Validate ObjectId
        # -----------------------------------------------------
        data_id = None
        try:

            data_id = ObjectId(id)

        except InvalidId:

            return None


        # -----------------------------------------------------
        # Get old data
        # -----------------------------------------------------

        old_docs = await db.pencacahan.find_one(
            {
                "_id": data_id
            }
        )


        if not old_docs:

            return None


        # -----------------------------------------------------
        # Timestamp
        # -----------------------------------------------------

        now = datetime.datetime.now(
            datetime.timezone.utc
        ).isoformat()


        update_data = {

            "updatedAt": now

        }


        # -----------------------------------------------------
        # Update berat
        # -----------------------------------------------------

        if berat is not None:

            update_data["berat"] = berat


        # -----------------------------------------------------
        # Upload foto
        # -----------------------------------------------------

        if foto is not None and foto.filename:

            extension = Path(
                foto.filename
            ).suffix.lower()


            # default png

            if not extension:

                extension = ".png"


            filename = (
                f"{uuid.uuid4().hex}"
                f"{extension}"
            )


            file_path = (
                FOTOS_DIR / filename
            )


            # Pastikan directory tersedia

            FOTOS_DIR.mkdir(
                parents=True,
                exist_ok=True
            )


            # Read file

            content = await foto.read()


            # Save

            file_path.write_bytes(
                content
            )


            # -------------------------------------------------
            # Delete old photo
            # -------------------------------------------------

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


            # -------------------------------------------------
            # Save URL
            # -------------------------------------------------

            update_data["foto"] = (
                f"/media/fotos/{filename}"
            )


        # -----------------------------------------------------
        # Update MongoDB
        # -----------------------------------------------------

        await db.pencacahan.update_one(

            {
                "_id": data_id
            },

            {
                "$set": update_data
            }

        )


        # -----------------------------------------------------
        # Get updated data
        # -----------------------------------------------------

        updated = await db.pencacahan.find_one(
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

    # ============================================================
    # DELETE
    # ============================================================

    @staticmethod
    async def delete(
        id
    ):

        # --------------------------------------------------------
        # VALIDATE ID
        # --------------------------------------------------------

        try:

            doc_id = ObjectId(
                str(id)
            )

        except (
            InvalidId,
            TypeError
        ):

            return {
                "success": False,
                "message":
                    "ID pencacahan tidak valid."
            }

        # --------------------------------------------------------
        # FIND
        # --------------------------------------------------------

        existing = await db.pencacahan.find_one(
            {
                "_id": doc_id
            }
        )

        if not existing:

            return {
                "success": False,
                "message":
                    "Pencacahan tidak ditemukan."
            }

        # --------------------------------------------------------
        # DELETE FOTO
        # --------------------------------------------------------

        old_foto = existing.get(
            "foto"
        )

        if old_foto:

            old_path = Path(
                str(old_foto).lstrip("/")
            )

            if (
                old_path.exists()
                and old_path.is_file()
            ):

                try:

                    old_path.unlink()

                except OSError as error:

                    print(
                        "Gagal menghapus foto:",
                        error
                    )

        # --------------------------------------------------------
        # DELETE BARCODE IMAGE
        # --------------------------------------------------------

        barcode_value = existing.get(
            "barcode"
        )

        if barcode_value:

            barcode_files = [

                BARCODES_DIR / f"{barcode_value}.png",

                BARCODES_DIR / f"{barcode_value}.jpg",

                BARCODES_DIR / f"{barcode_value}.jpeg",

            ]

            for barcode_file in barcode_files:

                if (
                    barcode_file.exists()
                    and barcode_file.is_file()
                ):

                    try:

                        barcode_file.unlink()

                    except OSError as error:

                        print(
                            "Gagal menghapus barcode:",
                            error
                        )

        # --------------------------------------------------------
        # DELETE DOCUMENT
        # --------------------------------------------------------

        await db.pencacahan.delete_one(
            {
                "_id": doc_id
            }
        )

        return {

            "success": True,

            "message":
                "Pencacahan berhasil dihapus.",

            "id":
                str(doc_id)
        }