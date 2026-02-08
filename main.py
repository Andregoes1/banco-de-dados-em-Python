from sqlalchemy import ForeignKey, create_engine, Column, String, Integer, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine("sqlite:///meubanco.db")
Session = sessionmaker(bind=db)
session = Session()

Base = declarative_base()

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String)
    email = Column("email", String)
    senha = Column("senha", String)
    ativo = Column("ativo", Boolean)

    def __init__(self, nome, email, senha, ativo=True):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo

#Livros
class Livro(Base):
    __tablename__ = "livros"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    titulo = Column("titulo", String)
    qtde_paginas = Column("qtde_paginas", Integer)
    dono = Column("dono", ForeignKey("usuarios.id"))

    def __init__(self, titulo, qtde_paginas, dono):
        self.titulo = titulo
        self.qtde_paginas = qtde_paginas
        self.dono = dono

Base.metadata.create_all(bind=db)

# CRUD 

  # C - Create
  #  usuario = Usuario(nome="André", email="qls@email.com", senha="123456")
  #  session.add(usuario)
  #  session.commit() 

  # R - Read
  # lista_usuarios = session.query(Usuario).all()

usuario_andre = session.query(Usuario).filter_by(email="qls@email.com").first()
print(usuario_andre)
print(usuario_andre.nome)
print(usuario_andre.email)

  # livro = Livro(titulo="Nome do Vento", qtde_paginas=1000, dono=usuario_andre.id)
  # session.add(livro)
  # session.commit()

  # U - Update
  #  usuario_andre.nome = "André Silva"
  #  session.add(usuario_andre)
  #  session.commit()

  #  D - Delete
  # session.delete(usuario_andre)
  # session.commit()