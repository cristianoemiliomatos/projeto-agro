from fastapi.types import DependencyCacheKey
import mysql.connector
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Form

from src.auth_router import verificar_admin
from database.connect import connect
from models.models import DeleteArea,AreaInput, InsumosInput, AplicacaoInput, Historico, AreasLoteInput

router = APIRouter(prefix="/user", tags=['users'])


@router.get("/")
def listar_areas():
    conexao = connect()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
        SELECT * FROM area
        """)
        areas = cursor.fetchall()
        return {"areas": areas}
    finally:
        cursor.close()
        conexao.close()


@router.post("/areas")
def criar_area(area: Annotated[AreaInput, Form()], admin: str = Depends(verificar_admin)):
    conexao = connect()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
        INSERT INTO area (nome, tamanho, cultura)
        VALUES (%s, %s, %s)
        """, (area.nome, area.tamanho, area.cultura))
        conexao.commit()
        return {"mensagem": "Área criada com sucesso", "id": cursor.lastrowid}
    except Exception:
        conexao.rollback()
        raise
    finally:
        cursor.close()
        conexao.close()



@router.post("/insumos")
def criar_insumo(insumo:Annotated[InsumosInput, Form()], admin: str = Depends(verificar_admin)):
    conexao = connect()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
        INSERT INTO insumos (nome, quantidade_p_recip, preco)
        VALUES (%s, %s, %s)
        """, (insumo.nome, insumo.quantidade, insumo.preco))
        conexao.commit()
        return {"mensagem": "Insumo criado com sucesso", "id": cursor.lastrowid}
    except Exception:
        conexao.rollback()
        raise
    finally:
        cursor.close()
        conexao.close()




@router.post("/aplicacao")
def criar_aplicacao(aplicacao:Annotated[AplicacaoInput, Form()], admin: str = Depends(verificar_admin)):
    conexao = connect()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
        INSERT INTO aplicacoes (id_insumo, id_area)
        VALUES (%s, %s)
        """, (aplicacao.id_insumo, aplicacao.id_area))
        conexao.commit()
        return {"mensagem": "Aplicação criada com sucesso", "id": cursor.lastrowid}
    except mysql.connector.Error as err:
        conexao.rollback()
        if err.errno == 1452:
            raise HTTPException(
                status_code=400,
                detail="id_insumo ou id_area informado não existe",
            )
        raise HTTPException(
            status_code=500,
            detail="Erro ao salvar aplicação no banco de dados",
        )
    except Exception:
        conexao.rollback()
        raise
    finally:
        cursor.close()
        conexao.close()


@router.post("/historico")
def historico(historico: Annotated[Historico, Form()], admin: str = Depends(verificar_admin)):
    conexao = connect()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
        INSERT INTO historico (id_insumo, id_area, data, cultura)
        VALUES (%s, %s, %s, %s)
        """, (historico.id_insumo, historico.id_area, historico.data, historico.cultura))
        conexao.commit()
        return {"mensagem": "Histórico criado com sucesso", "id": cursor.lastrowid}
    except mysql.connector.Error as err:
        conexao.rollback()
        if err.errno == 1452:
            raise HTTPException(
                status_code=400,
                detail="id_insumo ou id_area informado não existe",
            )
        raise HTTPException(
            status_code=500,
            detail="Erro ao salvar histórico no banco de dados",
        )
    except Exception:
        conexao.rollback()
        raise
    finally:
        cursor.close()
        conexao.close()


@router.post("/areas/lote")
def arealote(areas: Annotated[AreasLoteInput, Form()], admin: str = Depends(verificar_admin)):
    conexao = connect()
    cursor = conexao.cursor()
    try:
        for area in areas.areas:
            cursor.execute("""
            INSERT INTO area (nome, tamanho, cultura) VALUES (%s, %s, %s)
            """, (area.nome, area.tamanho, area.cultura))
        conexao.commit()
        return {"mensagem": "Áreas cadastradas com sucesso"}
    except Exception:
        conexao.rollback()
        raise
    finally:
        cursor.close()
        conexao.close()

@router.delete("/area/delete/{id_area}")
def deletar_area(id_area:int, admin: str = Depends(verificar_admin)):
    conexao = connect()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
        DELETE FROM area WHERE id = %s
        """, (id_area,))
        conexao.commit()
        return {"mensagem": "Área deletada com sucesso"}
    except Exception:
        conexao.rollback()
        raise
    finally:
        cursor.close()
        conexao.close()
    

