from fastapi import FastAPI, Form, UploadFile, File
from fastapi.responses import JSONResponse
import uvicorn
from extractor import extract
import uuid
import os

app = FastAPI()

@app.post("/extract_from_doc")
async def extract_from_doc(
    file: UploadFile = File(...),
    file_format: str = Form(...)
):
    # Read the uploaded file content
    content = await file.read()
    current_path = os.path.dirname(os.path.realpath(__file__))
    FILE_PATH = os.path.join(current_path, f"{uuid.uuid4()}.pdf")

    try:
        # Write the file to disk
        with open(FILE_PATH, "wb") as f:
            f.write(content)
    except Exception as e:
        print(f"Error writing file: {e}")
        return JSONResponse(content={"error": "Failed to write file"}, status_code=500)

    try:
        # Assuming extract returns a dictionary with the extracted data
        data = extract(FILE_PATH, file_format)
        print(file_format, FILE_PATH, data)
        response_data = {"status": "success", "data": data}
    except Exception as e:
        response_data = {"status": "error", "message": str(e)}
        # Log the exception for further investigation
        print(f"Error: {e}")
    finally:
        # Remove the file after processing
        if os.path.exists(FILE_PATH):
            os.remove(FILE_PATH)

    # Return as a valid JSON response
    return JSONResponse(content=response_data)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
