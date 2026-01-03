from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoices
from datetime import date, datetime


class UserProfileSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[str]
    age: Optional[int]

class UserProfileLoginSchema(BaseModel):
    username: str
    password: str


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    status: StatusChoices
    phone_number: Optional[str]
    age: Optional[int]
    date_registered: date


class CategoryInputSchema(BaseModel):
    id: int
    category_image: str
    category_name: str

class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name: str



class SubCategoryInputSchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int

class SubCategoryOutSchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int


class ProductInputSchema(BaseModel):
    subcategory_id: int
    product_name: str
    price: int
    article_number: int
    description: str
    video: Optional[str]
    product_type: bool


class ProductOutSchema(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    price: int
    article_number: int
    description: str
    video: Optional[str]
    product_type: bool
    created_date: date


class ProductImageInputSchema(BaseModel):
    id: int
    image: str
    product_id: int

class ProductImageOutSchema(BaseModel):
    id: int
    image: str
    product_id: int


class ReviewInputSchema(BaseModel):
    user_id: int
    product_id: int
    comment: str


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    comment: str
    stars: int
    created_date: datetime

