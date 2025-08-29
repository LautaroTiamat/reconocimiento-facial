import json
from sqlalchemy.orm import Session
from app import models, database

def add_person(cuil: str, encoding: list):
    db = database.SessionLocal()
    person = models.Person(cuil=cuil, encoding=json.dumps(encoding))
    db.add(person)
    db.commit()
    db.close()

def get_all_persons():
    db = database.SessionLocal()
    persons = db.query(models.Person).all()
    db.close()
    return [{"cuil": p.cuil, "encoding": json.loads(p.encoding)} for p in persons]
