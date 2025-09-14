from sqlmodel import SQLModel, Field
from typing import Optional

class Client(SQLModel, table=True):
    """
    Модель клиента для базы данных.
    """
    client_id: Optional[int] = Field(default=None, primary_key=True)
    driver_license: str = Field(max_length=10, unique=True, index=True)
    full_name: str = Field(max_length=255)
    passport_data: str = Field(max_length=255)
    address: str
    is_active: bool = Field(default=True)

    class Config:
        orm_mode = True

class ClientCreate(SQLModel):
    driver_license: str
    full_name: str
    passport_data: str
    address: str
    
class ClientUpdate(SQLModel):
    full_name: Optional[str] = None
    passport_data: Optional[str] = None
    address: Optional[str] = None
    is_active: Optional[bool] = None