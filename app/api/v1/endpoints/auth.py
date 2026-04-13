from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.dependencies import get_session
from app.models.models import User
from app.core.security import bcrypt_context
from app.schemas.auth import UsuarioResponse
from app.schemas.auth import Usuario

router = APIRouter()


@router.get("/",  summary="Auth da API") 

async def home_auth():
    """
    Home da API de autenticacao.
    """
    return {"message": "Auth API"}

@router.post("/criar-usuario", summary="Criar usuario", response_model=UsuarioResponse)
async def criar_usuario(usuario_schema: Usuario, session: Session = Depends(get_session)):
    usuario = session.query(User).filter(User.email==usuario_schema.email).first()
    if usuario:
       raise HTTPException(status_code=400, detail="Usuário já cadastrado")
    else: 
        senha_criptografada = bcrypt_context.hash(usuario_schema.password)
        novo_usuario = User(usuario_schema.name, usuario_schema.email, senha_criptografada,usuario_schema.ativo, usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return novo_usuario
