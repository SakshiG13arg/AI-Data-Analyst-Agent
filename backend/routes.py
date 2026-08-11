from fastapi import APIRouter, UploadFile, File, HTTPException
import os

from backend.utils import save_uploaded_file, load_dataset

router = APIRouter()


@router.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "AI Data Analyst Agent"
    }


@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    """Upload and validate a CSV or Excel dataset."""

    allowed_extensions = [".csv", ".xlsx", ".xls"]

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only CSV and Excel files are supported."
        )

    file_path = save_uploaded_file(file)

    try:
        df = load_dataset(file_path)
    except Exception as e:
        if os.path.exists(file_path):
            os.remove(file_path)

        raise HTTPException(
            status_code=400,
            detail=f"Could not read dataset: {str(e)}"
        )

    return {
        "filename": file.filename,
        "rows": len(df),
        "columns": len(df.columns),
        "columns_list": df.columns.tolist()
    }