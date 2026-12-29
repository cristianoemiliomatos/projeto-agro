from datetime import datetime, timedelta, timezone
import hashlib
import hmac
import os

from dotenv import load_dotenv
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
import jwt

from database.connect import connect
from models.models import Admininput

load_dotenv(override=True)

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 120

auth_router = APIRouter(prefix="/auth", tags=['auth'])

# OAuth2PasswordBearer é para aparecer o botão Authorize no docs
ouath2_schemas = OAuth2PasswordBearer(tokenUrl="/auth/login")
ouath2_optional = OAuth2PasswordBearer(tokenUrl="/auth/login", auto_error=False)

def gerar_hash_senha(senha:str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 100_000)
    return f"{salt.hex()}:{digest.hex()}"

def verificar_senha(senha:str, senha_hash:str) ->bool:
    
    try:
        salt_hex, hash_hex = senha_hash.split(":",1)
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(hash_hex)
    except ValueError:
        return False
    atual = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 100_000)
    return hmac.compare_digest(atual, esperado)

def criar_token(login:str) -> str:
    expiracao = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    payload = {"sub":login, "exp":expiracao}
    return jwt.encode(payload, SECRET_KEY,algorithm=ALGORITHM)

def verificar_admin(token:str = Depends(ouath2_schemas)) -> str:
    erro_auth = HTTPException(
        status_code= status.HTTP_401_UNAUTHORIZED,
        detail="Token invalido ou expirado",
        headers={"WWW-Authenticate": "Bearer"}
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        login = payload.get("sub")
        if not login:
            raise erro_auth
        return login
    except jwt.PyJWTError:
        raise erro_auth

@auth_router.post("/registrar", status_code=status.HTTP_201_CREATED)
def registrar_admin(admin:Admininput,token:str | None = Depends(ouath2_optional)):
    
    conexao = connect()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
        SELECT COUNT(*) FROM admins
        """)
        (total_admin,) = cursor.fetchone()
        if total_admin > 0:
            if not token:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Autenticação necessaria para cadastrar novos admins",
                    headers={"WWW-Authenticate":"Bearer"}
                )
            verificar_admin(token)
        cursor.execute("SELECT id FROM admins WHERE login = %s", (admin.login,))
        if cursor.fetchone():
            raise HTTPException(
                status_code =status.HTTP_400_BAD_REQUEST,
                detail="Ja existe um admin com esse login"
            )
        senha_hash = gerar_hash_senha(admin.senha)
        cursor.execute("""
            INSERT INTO admins (login, senha_hash)
            VALUES (%s, %s)
        """, (admin.login, senha_hash))

        conexao.commit()
        return {"mensagem":"Admin cadastrado com sucesso", "id":cursor.lastrowid}
    
    
    finally:
        cursor.close()
        conexao.close()

@auth_router.post("/login")
def login_admin(form_data:OAuth2PasswordRequestForm = Depends()):
    conexao = connect()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
        SELECT login,senha_hash FROM admins WHERE login = %s
        """, (form_data.username,))

        registro = cursor.fetchone()
        if not registro or not verificar_senha(form_data.password, registro[1]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Login ou senha invalida",
                headers={"WWW-Authenticate":"Bearer"}
            )
        token = criar_token(registro[0])
        return {"access_token":token, "token_type":"bearer"}
    finally:
        cursor.close()
        conexao.close()


@auth_router.get("/me")
def obter_admin_atual(login: str = Depends(verificar_admin)):
    """Retorna o administrador identificado pelo token enviado pelo cliente."""
    return {"login": login}
    



        
        
