from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine, Base
from models import User
from schemas import User as UserSchema

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "API funcionando"}

@app.post("/users")
def create_user(
    user: UserSchema,
    db: Session = Depends(get_db)
):

    db_user = User(
        name=user.name,
        age=user.age
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return {
        "message": "Usuário criado"
    }

@app.get("/users")
def get_users(
    db: Session = Depends(get_db)
):

    users = db.query(User).all()

    return users

@app.get("/users/{user_id}")
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "erro": "Usuário não encontrado"
        }

    return user

@app.put("/users/{user_id}")
def update_user(
    user_id: int,
    updated_user: UserSchema,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "erro": "Usuário não encontrado"
        }

    user.name = updated_user.name
    user.age = updated_user.age

    db.commit()
    db.refresh(user)

    return {
        "message": "Usuário atualizado",
        "user": user
    }

@app.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "erro": "Usuário não encontrado"
        }

    db.delete(user)
    db.commit()

    return {
        "message": "Usuário deletado"
    }  