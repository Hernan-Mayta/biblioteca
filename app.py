from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///library.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# TABLA INTERMEDIA N - M
libro_genero = db.Table(
    "libro_genero",
    db.Column("libro_id", db.Integer, db.ForeignKey("libros.id"), primary_key=True),
    db.Column("genero_id", db.Integer, db.ForeignKey("generos.id"), primary_key=True)
)

class Autor(db.Model):
    __tablename__ = "autores"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100))

    # Relación 1 - N
    libros = db.relationship("Libro",
        back_populates="autor",cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"Autor: {self.nombre} | Nacionalidad: {self.nacionalidad}"

class Libro(db.Model):
    __tablename__ = "libros"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    anio = db.Column(db.Integer)

    # Llave foránea
    autor_id = db.Column(db.Integer, db.ForeignKey("autores.id"))

    # Relación con Autor
    autor = db.relationship("Autor", back_populates="libros")

    # Relación N - M con Género
    generos = db.relationship("Genero",secondary=libro_genero,
        back_populates="libros"
    )

    def __repr__(self):
        return f"Libro: {self.titulo} | Año: {self.anio}"

class Genero(db.Model):
    __tablename__ = "generos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)

    libros = db.relationship("Libro", secondary=libro_genero, back_populates="generos"
    )

    def __repr__(self):
        return f"Genero: {self.nombre}"

def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada exitosamente")

def insertar_datos():
    with app.app_context():

        # AUTORES
        autor1 = Autor(
            nombre="Gabriel García Márquez",
            nacionalidad="Colombiano"
        )

        autor2 = Autor(
            nombre="Julio Verne",
            nacionalidad="Frances"
        )

        autor3 = Autor(
            nombre="Isaac Asimov",
            nacionalidad="Ruso-Americano"
        )

        # GENEROS
        genero1 = Genero(nombre="Ficción")
        genero2 = Genero(nombre="Ciencia")
        genero3 = Genero(nombre="Historia")
        genero4 = Genero(nombre="Tecnología")

        # LIBROS
        libro1 = Libro(
            titulo="Cien años de soledad",
            anio=1967,
            autor=autor1
        )

        libro2 = Libro(
            titulo="El amor en los tiempos del cólera",
            anio=1985,
            autor=autor1
        )

        libro3 = Libro(
            titulo="Viaje al centro de la Tierra",
            anio=1864,
            autor=autor2
        )

        libro4 = Libro(
            titulo="20 mil leguas de viaje submarino",
            anio=1870,
            autor=autor2
        )

        libro5 = Libro(
            titulo="Fundación",
            anio=1951,
            autor=autor3
        )

        libro1.generos.extend([genero1, genero3])
        libro2.generos.append(genero1)
        libro3.generos.extend([genero1, genero2])
        libro4.generos.extend([genero1, genero2])
        libro5.generos.extend([genero1, genero2, genero4])
        db.session.add_all([
            autor1, autor2, autor3,
            genero1, genero2, genero3, genero4,
            libro1, libro2, libro3, libro4, libro5
        ])
        db.session.commit()
        print("Datos insertados correctamente")

def consultar_datos():
    with app.app_context():
        print("\n===== AUTORES Y SUS LIBROS =====")
        autores = Autor.query.all()

        for autor in autores:
            print(f"\n{autor.nombre} escribió:")
            for libro in autor.libros:
                print(f" - {libro.titulo} ({libro.anio})")
        print("\n===== GENEROS Y SUS LIBROS =====")
        generos = Genero.query.all()

        for genero in generos:
            print(f"\nGenero: {genero.nombre}")
            for libro in genero.libros:
                print(f" - {libro.titulo}")

def actualizar_datos():
    with app.app_context():
        print("\nActualizando titulo de un libro")
        libro = Libro.query.filter_by(id=1).first()

        if libro:
            libro.titulo = "Cien años de soledad - Edición Especial"
            db.session.commit()
            print("Libro actualizado correctamente")

        else:
            print("Libro no encontrado")

def eliminar_datos():
    with app.app_context():
        print("\nEliminando autor y libros en cascada")
        autor = Autor.query.filter_by(id=1).first()

        if autor:
            db.session.delete(autor)
            db.session.commit()
            print("Autor eliminado correctamente")

        else:
            print("Autor no encontrado")

if __name__ == "__main__":
    #init_db()
    #insertar_datos()
    #consultar_datos()
    #actualizar_datos()
    eliminar_datos()
    consultar_datos()