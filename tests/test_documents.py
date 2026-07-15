from io import BytesIO

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_upload_pdf():
    pdf = BytesIO(b"%PDF-1.4 Fake PDF")

    response = client.post(
        "/documents/upload",
        files={
            "file": (
                "test.pdf",
                pdf,
                "application/pdf",
            )
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["filename"] == "test.pdf"
    assert data["content_type"] == "application/pdf"


def test_upload_non_pdf():
    txt = BytesIO(b"hello")

    response = client.post(
        "/documents/upload",
        files={
            "file": (
                "notes.txt",
                txt,
                "text/plain",
            )
        },
    )

    assert response.status_code == 400