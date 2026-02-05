from pydantic import BaseModel, EmailStr, Field


class ProductBase(BaseModel):
    name: str
    description: str
    price: float = Field(gt=0)
    image_url: str = ""


class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True


class CartItem(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class OrderCreate(BaseModel):
    customer_name: str
    customer_email: EmailStr
    items: list[CartItem]


class OrderItemOut(BaseModel):
    product_id: int
    quantity: int
    price: float

    class Config:
        from_attributes = True


class OrderOut(BaseModel):
    id: int
    customer_name: str
    customer_email: EmailStr
    total: float
    items: list[OrderItemOut]

    class Config:
        from_attributes = True
