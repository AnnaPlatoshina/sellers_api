from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, get_db

# Создаем таблицы в базе данных
models.Base.metadata.create_all(bind=engine)

# Создаем приложение FastAPI
app = FastAPI(
    title="Sellers API",
    description="Простое API для управления продавцами",
    version="1.0.0"
)


# A. Получение всех продавцов
@app.get("/sellers", response_model=List[schemas.SellerResponse])
def get_all_sellers(db: Session = Depends(get_db)):
    """
    Получить список всех продавцов
    """
    sellers = db.query(models.Seller).all()
    return sellers


# B. Обновление одного продавца
@app.put("/sellers/{seller_id}/update", response_model=schemas.SellerResponse)
def update_seller(
        seller_id: int,
        seller_data: schemas.SellerUpdate,
        db: Session = Depends(get_db)
):
    """
    Обновить данные продавца по ID
    """
    # Ищем продавца в базе
    db_seller = db.query(models.Seller).filter(models.Seller.id == seller_id).first()

    # Если не нашли - возвращаем ошибку
    if not db_seller:
        raise HTTPException(status_code=404, detail="Продавец не найден")

    # Обновляем только те поля, которые переданы
    update_data = seller_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_seller, field, value)

    # Сохраняем изменения
    db.commit()
    db.refresh(db_seller)

    return db_seller


# C. Получение одного продавца по ID
@app.get("/sellers/{seller_id}", response_model=schemas.SellerResponse)
def get_seller(seller_id: int, db: Session = Depends(get_db)):
    """
    Получить данные одного продавца по ID
    """
    seller = db.query(models.Seller).filter(models.Seller.id == seller_id).first()

    if not seller:
        raise HTTPException(status_code=404, detail="Продавец не найден")

    return seller


# Добавим также метод для создания продавцов (чтобы было что тестировать)
@app.post("/sellers/", response_model=schemas.SellerResponse)
def create_seller(seller: schemas.SellerCreate, db: Session = Depends(get_db)):
    """
    Создать нового продавца
    """
    db_seller = models.Seller(
        name=seller.name,
        email=seller.email,
        phone=seller.phone,
        city=seller.city
    )

    db.add(db_seller)
    db.commit()
    db.refresh(db_seller)

    return db_seller


# Корневой endpoint для проверки
@app.get("/")
def read_root():
    return {"message": "Sellers API работает! Перейдите на /docs для документации"}