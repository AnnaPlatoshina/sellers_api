from pydantic import BaseModel


# Схема для создания продавца
class SellerCreate(BaseModel):
    name: str
    email: str
    phone: str
    city: str


# Схема для обновления продавца
class SellerUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    city: str | None = None


# Схема для ответа (чтения данных)
class SellerResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    city: str

    class Config:
        from_attributes = True  # Заменили orm_mode на from_attributes