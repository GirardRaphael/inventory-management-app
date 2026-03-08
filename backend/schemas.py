from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    category: str = Field(..., min_length=1, max_length=100)
    quantity: int = Field(..., ge=0)
    price: float = Field(..., ge=0)

class ProductResponse(BaseModel):
    id: int
    name: str
    category: str
    quantity: int
    price: float

    class Config:
        from_attributes = True