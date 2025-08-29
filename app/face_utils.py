import face_recognition
import numpy as np

def get_face_encodings(img):
    return face_recognition.face_encodings(img)

def match_faces(encodings, known_persons, tolerance=0.5):
    known_encodings = [np.array(p["encoding"]) for p in known_persons]
    known_cuils = [p["cuil"] for p in known_persons]

    results = []
    for face_encoding in encodings:
        if not known_encodings:
            results.append("unknown")
            continue

        distances = face_recognition.face_distance(known_encodings, face_encoding)
        best_idx = np.argmin(distances)
        if distances[best_idx] < tolerance:
            results.append(known_cuils[best_idx])
        else:
            results.append("unknown")
    return results
