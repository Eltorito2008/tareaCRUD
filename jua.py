import psycopg
from fastapi import FastAPI, depends
from pydantic import BaseModel

class alumno(BaseModel):
    nombre: str
    apellido: str


def getconnection():
    try:
        con = psycopg.connect(connectionString, sslmode="require")
        yield con
    finally:
        con.close()

def tabla():
        connect = psycopg.connect("test.db")
        connect.execute(
            "CREATE TABLE IF NOT EXIST alumno(id INTEGER PRYMARI KEY,nombre TEXT,apellido TEXT)"
        )
        connect.commit()
        connect.close()

tabla()

app = FastAPI()
@app.get("/")
def raiz(db: psycopg.connection = depends(connect)):
        res = db.execute("SELECT id,nombre,apellido  FROM  alumno").fetchall()
        return [dict(item) for item in res]

@app.post("/agregar_alumnos")
def postalumno(alumno: alumno, db: psycopg.connection = depends(connect)):
    if alumno:
        db.execute(
            "INSERT INTO alumno(nombre,apellido)VALUES(%s,%s)",
            (alumno.nombre, alumno.apellido),
        )
        db.commit()
        return {"msg": "alumno agregado"}
    else:
        return {"msg": "error al validar datos ingrese corrextamente los datos"}

@app.put("/modificar_alumno/{id}")
def putEstudiante(
    id: int, alumno: alumno, db: psycopg.Connection = depends(connect)
    ):
    cursor = db.cursor()
    if alumno:
        cursor.execute(
            "UPDATE alumno SET nombre = %s, apellido = %s WHERE id = %s",
                (alumno.nombre, alumno.apellido, id),
            )
        db.commit()
        return {"msg": "El alumno fue modificado"}
    else:
        return {"msg": "Faltaron datos"}


@app.delete("/eliminar_alumno/{id}")
def deletealumnos(id: int, db: psycopg.Connection = depends(connect)):
    db.execute("DELETE from alumno WHERE id = %s", (id,))
    db.commit()
    return {"msg": "alumno eliminado"}
