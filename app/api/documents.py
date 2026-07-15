from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.services.document_service import document_service

router = APIRouter(
    prefix="/documents",
    tags=["documents"],
)


@router.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile = File(...),
) -> dict[str, str | int]:
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are supported.",
        )

    document = await document_service.process_upload(file)

    if document.size_bytes == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded file is empty.",
        )

    return {
        "message": "Document uploaded successfully.",
        "filename": document.filename,
        "content_type": document.content_type,
        "size_bytes": document.size_bytes,
    }