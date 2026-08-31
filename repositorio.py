async def obtener_autores(conn) -> list[dict]:
    rows = await conn.fetch("SELECT * FROM autores ORDER BY id")
    return [dict(row) for row in rows]


async def obtener_autor(conn, autor_id: int) -> dict | None:
    row = await conn.fetchrow("SELECT * FROM autores WHERE id = $1", autor_id)
    return dict(row) if row else None


async def crear_autor(conn, nombre: str, pais: str | None, nacimiento: int | None) -> dict:
    row = await conn.fetchrow(
        "INSERT INTO autores (nombre, pais, nacimiento) VALUES ($1, $2, $3) RETURNING *",
        nombre, pais, nacimiento,
    )
    return dict(row)


async def actualizar_autor(conn, autor_id, nombre, pais, nacimiento) -> dict | None:
    row = await conn.fetchrow(
        "UPDATE autores SET nombre = $1, pais = $2, nacimiento = $3 WHERE id = $4 RETURNING *",
        nombre, pais, nacimiento, autor_id,
    )
    return dict(row) if row else None


async def eliminar_autor(conn, autor_id: int) -> bool:
    result = await conn.execute("DELETE FROM autores WHERE id = $1", autor_id)
    return result == "DELETE 1"


"""Esta aqui"""

async def obtener_libros(conn) -> list[dict]:
    rows = await conn.fetch("SELECT * FROM libros ORDER BY id")
    return [dict(row) for row in rows]


async def obtener_libro(conn, libro_id: int) -> dict | None:
    row = await conn.fetchrow("SELECT * FROM libros WHERE id = $1", libro_id)
    return dict(row) if row else None


async def crear_libro(conn, nombre: str, anio: int) -> dict:
    row = await conn.fetchrow(
        "INSERT INTO libros (nombre, anio) VALUES ($1, $2) RETURNING *",
        nombre, anio,
    )
    return dict(row)


async def actualizar_libro(conn, libro_id, nombre, anio) -> dict | None:
    row = await conn.fetchrow(
        "UPDATE libros SET nombre = $1, anio = $2 WHERE id = $3 RETURNING *",
        nombre, anio, libro_id,
    )
    return dict(row) if row else None


async def eliminar_libro(conn, libro_id: int) -> bool:
    result = await conn.execute("DELETE FROM libros WHERE id = $1", libro_id)
    return result == "DELETE 1"

async def libro_autor(conn, libro_id: int) -> list[dict] | None:
    rows = await conn.fetch(
        "SELECT autores.* FROM autores JOIN escrito ON autores.id = escrito.id_autor WHERE escrito.id_libro = $1", libro_id)
    return [dict(row) for row in rows]

async def autor_libro(conn, autor_id: int) -> list[dict] | None:
    rows = await conn.fetch(
        "SELECT libros.* FROM libros JOIN escrito ON libros.id = escrito.id_libro WHERE escrito.id_autor = $1", autor_id)
    return [dict(row) for row in rows]