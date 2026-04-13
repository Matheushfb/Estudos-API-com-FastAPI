from pydantic import BaseModel
from typing import Optional

class UsuarioResponse(BaseModel):
    name: str
    email: str
    ativo: Optional[bool]
    admin: Optional[bool]

class Usuario(BaseModel):
    name: str
    email: str
    password: str   
    ativo: Optional[bool]
    admin: Optional[bool]
    
    class Config:
        from_attributes = True
