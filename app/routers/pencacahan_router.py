from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException,
    Query,
)

from app.services.pencacahan_service import (
    PencacahanService
)


router = APIRouter()


# ============================================================
# GET LIST
# ============================================================

@router.get(
    "",
    summary="Ambil data pencacahan"
)
async def get_pencacahan(

    page: int = Query(
        1,
        ge=1
    ),

    limit: int = Query(
        10,
        ge=1
    ),

    search: str = Query(
        ""
    )
):

    return await PencacahanService.get(
        page=page,
        limit=limit,
        search=search
    )


# ============================================================
# GET UNIT BY BARCODE
# ============================================================

@router.get(
    "/unit/barcode/{barcode}",
    summary="Cari unit berdasarkan barcode"
)
async def get_unit_by_barcode(
    barcode: str
):

    unit = await (
        PencacahanService
        .get_unit_by_barcode(
            barcode
        )
    )

    print("masuk")

    if not unit:

        raise HTTPException(
            status_code=404,
            detail="Unit dengan barcode tersebut tidak ditemukan."
        )

    return {
        "success": True,
        "data": unit
    }


# ============================================================
# GET ONE
# ============================================================

@router.get(
    "/{id}",
    summary="Detail pencacahan"
)
async def get_one(
    id: str
):

    data = await (
        PencacahanService
        .get_one(id)
    )

    if not data:

        raise HTTPException(
            status_code=404,
            detail="Pencacahan tidak ditemukan."
        )

    return data


# ============================================================
# CREATE
# ============================================================

@router.post(
    "",
    summary="Buat pencacahan berdasarkan unit"
)
async def create_pencacahan(

    unit_barcode: str = Form(...),

    berat: float = Form(...),

):

    try:

        print("masuk OYYY")
        print(unit_barcode)
        print(berat)

        result = await (
            PencacahanService.post(
                unit_barcode=unit_barcode,
                berat=berat,
            )
        )

        return result

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Gagal membuat pencacahan: {str(e)}"
        )


# ============================================================
# TAMBAH / UPLOAD FOTO
# ============================================================

@router.put(
    "/{id}/foto",
    summary="Tambah atau upload foto pencacahan"
)
async def upload_foto_pencacahan(

    id: str,

    foto: UploadFile = File(...)
):

    try:

        result = await (
            PencacahanService
            .update_foto(
                id=id,
                foto=foto
            )
        )

        return result

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=500,
            detail=f"Gagal mengupload foto: {str(e)}"
        )


# ============================================================
# UPDATE
# ============================================================

@router.put(
    "/{id}",
    summary="Update pencacahan"
)
async def update_pencacahan(

    id: str,

    berat: float | None = Form(
        None
    ),

    foto: UploadFile | None = File(
        None
    )
):

    try:

        result = await (
            PencacahanService.put(
                id=id,
                berat=berat,
                foto=foto
            )
        )

        if not result:

            raise HTTPException(
                status_code=404,
                detail="Pencacahan tidak ditemukan."
            )

        return result

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except HTTPException:

        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Gagal update pencacahan: {str(e)}"
        )


# ============================================================
# DELETE
# ============================================================

@router.delete(
    "/{id}",
    summary="Hapus pencacahan"
)
async def delete_pencacahan(
    id: str
):

    result = await (
        PencacahanService.delete(
            id
        )
    )

    if not result.get(
        "success"
    ):

        raise HTTPException(
            status_code=404,
            detail="Pencacahan tidak ditemukan."
        )

    return result