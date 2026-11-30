from fastapi import APIRouter, File, Form, HTTPException, Query, UploadFile, status
from pydantic import BaseModel

from app.services.unit_service import UnitService
from fastapi.responses import StreamingResponse
router = APIRouter()


class UnitCreate(BaseModel):
    berat: float


@router.get("", summary="Ambil daftar unit dengan pagination & pencarian")
async def get_units(
    page: int = Query(1, ge=1, description="Nomor halaman"),
    limit: int = Query(10, ge=1, le=100, description="Jumlah data per halaman"),
    search: str = Query("", description="Cari berdasarkan barcode"),
):
    return await UnitService.get(page=page, limit=limit, search=search)


@router.get("/{id}", summary="Ambil detail satu unit berdasarkan ID")
async def get_unit_by_id(id: str):
    result = await UnitService.get_one(id=id)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit dengan id '{id}' tidak ditemukan",
        )

    return result

@router.get(
    "/export/data",
    summary="Export data unit ke Excel"
)
async def export_unit_excel(
    search: str = Query(
        default=""
    )
):

    excel_file = await UnitService.export_excel(
        search=search
    )

    return StreamingResponse(
        excel_file,
        media_type=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        ),
        headers={
            "Content-Disposition":
                'attachment; filename="data_unit.xlsx"'
        }
    )

@router.get("/pencacahan/{unit_barcode}", summary="Ambil detail satu unit berdasarkan ID")
async def get_pencacahan_by_barcode(
        page: int = Query(1, ge=1, description="Nomor halaman"),
        limit: int = Query(10, ge=1, le=100, description="Jumlah data per halaman"),
        search: str = Query("", description="Cari berdasarkan barcode"),
        unit_barcode: str = None,
    ):

    result = await UnitService.get_pencacahan_list(page=page, limit=limit, search=search,unit_barcode=unit_barcode)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit dengan id '{id}' tidak ditemukan",
        )

    return result


@router.post("", status_code=status.HTTP_201_CREATED, summary="Buat unit baru & generate barcode")
async def create_unit(data: UnitCreate):
    return await UnitService.post(berat=data.berat)


@router.put("/{id}", summary="Update data berat atau foto unit")
async def update_unit(
    id: str,
    berat: float | None = Form(default=None),
    foto: UploadFile | None = File(default=None),
):
    updated = await UnitService.put(
        id=id,
        berat=berat,
        foto=foto,
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit dengan id '{id}' tidak ditemukan",
        )

    return updated


@router.delete("/{id}", summary="Hapus unit berdasarkan ID")
async def delete_unit(id: str):
    result = await UnitService.delete(id=id)

    if not result.get("success"):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit dengan id '{id}' tidak ditemukan",
        )

    return result