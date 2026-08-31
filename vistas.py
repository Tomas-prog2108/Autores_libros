from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates

from dependencias import ConnectionDep
from esquemas import AutorActualizar, AutorCrear, LibroCrear, LibroActualizar
from repositorio import (
    actualizar_autor, crear_autor, eliminar_autor,
    obtener_autor, obtener_autores, obtener_libros, obtener_libro, crear_libro, 
    actualizar_libro, eliminar_libro, libro_autor, autor_libro,
)


router = APIRouter(tags=["vistas"])
templates = Jinja2Templates(directory="templates")



@router.get("/")
async def Bienvenido(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
    )


@router.get("/autores")
async def listar_autores(request: Request, conn: ConnectionDep):
    autores = await obtener_autores(conn)
    return templates.TemplateResponse(
        request=request,
        name="autores.html",
        context={"autores": autores},
    )


@router.post("/autores")
async def crear_autor_vista(
    request: Request,
    conn: ConnectionDep,
    nombre: str = Form(),
    pais: str | None = Form(default=None),
    nacimiento: int | None = Form(default=None),
):
    autor = AutorCrear(nombre=nombre, pais=pais, nacimiento=nacimiento)
    await crear_autor(conn, autor.nombre, autor.pais, autor.nacimiento)
    autores = await obtener_autores(conn)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/tabla_autores.html",
        context={"autores": autores},
    )


@router.get("/autores/{autor_id}/editar")
async def editar_autor_vista(request: Request, conn: ConnectionDep, autor_id: int):
    autor = await obtener_autor(conn, autor_id)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/fila_editar_autor.html",
        context={"autor": autor},
    )


@router.get("/autores/{autor_id}/cancelar")
async def cancelar_edicion_vista(request: Request, conn: ConnectionDep, autor_id: int):
    autor = await obtener_autor(conn, autor_id)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/fila_autor.html",
        context={"autor": autor},
    )


@router.put("/autores/{autor_id}")
async def actualizar_autor_vista(
    request: Request,
    conn: ConnectionDep,
    autor_id: int,
    nombre: str = Form(),
    pais: str | None = Form(default=None),
    nacimiento: int | None = Form(default=None),
):
    autor = AutorActualizar(nombre=nombre, pais=pais, nacimiento=nacimiento)
    await actualizar_autor(conn, autor_id, autor.nombre, autor.pais, autor.nacimiento)
    autor_actualizado = await obtener_autor(conn, autor_id)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/fila_autor.html",
        context={"autor": autor_actualizado},
    )


@router.delete("/autores/{autor_id}")
async def eliminar_autor_vista(request: Request, conn: ConnectionDep, autor_id: int):
    await eliminar_autor(conn, autor_id)
    autores = await obtener_autores(conn)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/tabla_autores.html",
        context={"autores": autores},
    )

"""Aqui"""

@router.get("/libros")
async def listar_libros(request: Request, conn: ConnectionDep):
    libros = await obtener_libros(conn)
    autores = await obtener_autores(conn)
    return templates.TemplateResponse(
        request=request,
        name="libros.html",
        context={"libros": libros, "autores": autores},
    )

@router.post("/libros")
async def crear_libros_vista(
    request: Request, 
    conn: ConnectionDep,
    nombre: str = Form(),
    anio: int = Form(),
    ):
    libro = LibroCrear(nombre=nombre, anio=anio)
    await crear_libro(conn, libro.nombre, libro.anio)
    libros = await obtener_libros(conn)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/tabla_libros.html",
        context={"libros": libros},
    )

@router.get("/libros/{libro_id}/editar")
async def editar_libro_vista(request: Request, conn: ConnectionDep, libro_id: int):
    libro = await obtener_libro(conn, libro_id)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/fila_editar_libro.html",
        context={"libro": libro}
    )

@router.get("/libros/{libro_id}/cancelar")
async def cancelar_edicion_libro(request: Request, conn: ConnectionDep, libro_id: int):
    libro = await obtener_libro(conn, libro_id)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/fila_libro.html",
        context={"libro": libro}
    )

@router.put("/libros/{libro_id}")
async def actualizar_libro_vista (
    request: Request,
    conn: ConnectionDep,
    libro_id: int,
    nombre: str = Form(),
    anio: int = Form(),
):
    libro = LibroActualizar(nombre=nombre, anio=anio)
    await actualizar_libro(conn, libro_id, libro.nombre, libro.anio)
    libro_actualizado = await obtener_libro(conn, libro_id)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/fila_libro.html",
        context={"libro": libro_actualizado},
    )

@router.delete("/libros/{libro_id}")
async def eliminar_libro_vista(request: Request, conn: ConnectionDep, libro_id: int):
    await eliminar_libro(conn, libro_id)
    libros = await obtener_libros(conn)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/tabla_libros.html",
        context={"libros": libros},
    )

@router.get("/libros/{libro_id}/autores")
async def fila_libro_autor(request: Request, conn: ConnectionDep, libro_id: int):
    autores = await libro_autor(conn, libro_id)
    libro = await obtener_libro(conn, libro_id)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/fila_libro_autor.html",
        context={"autores": autores, "libro": libro}
    )

@router.get("/autores/{autor_id}/libros")
async def fila_autor_libro(request: Request, conn: ConnectionDep, autor_id: int):
    autor = await obtener_autor(conn, autor_id)
    libros = await autor_libro(conn, autor_id)
    return templates.TemplateResponse(
        request=request,
        name="respuestas/fila_autor_libro.html",
        context={"autor": autor, "libros": libros}
    )





