from dataclasses import dataclass

from fastapi import UploadFile


@dataclass(frozen=True)
class UploadedDocument:
    filename: str
    content_type: str
    size_bytes: int


class DocumentService:
    async def process_upload(self, file: UploadFile) -> UploadedDocument:
        content = await file.read()

        return UploadedDocument(
            filename=file.filename or "unknown.pdf",
            content_type=file.content_type or "application/octet-stream",
            size_bytes=len(content),
        )


document_service = DocumentService()