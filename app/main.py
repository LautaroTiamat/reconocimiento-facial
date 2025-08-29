from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import JSONResponse
import cv2
import numpy as np

from app import crud, face_utils, database, schemas

app = FastAPI()

database.init_db()

@app.post("/register", response_model=schemas.RegisterResponse)
async def register(cuil: str = Form(...), image: UploadFile = None):
    contents = await image.read()
    np_img = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    encodings = face_utils.get_face_encodings(img)
    if not encodings:
        return JSONResponse(content={"error": "No se detectó ningún rostro"}, status_code=400)

    encoding = encodings[0].tolist()
    crud.add_person(cuil, encoding)

    return {"message": f"CUIL {cuil} registrado correctamente", "cuil": cuil}

@app.post("/recognize", response_model=schemas.RecognizeResponse)
async def recognize(image: UploadFile):
    contents = await image.read()
    np_img = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    encodings = face_utils.get_face_encodings(img)
    if not encodings:
        return JSONResponse(content={"error": "No se detectó ningún rostro"}, status_code=400)

    known = crud.get_all_persons()
    matches = face_utils.match_faces(encodings, known)

    return {"matches": matches}
