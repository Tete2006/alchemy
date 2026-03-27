from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import date

Base = declarative_base()

class Livro(Base):
    __tablename__ = 'livros'

    id = Column(Integer, primary_key=True)
    titulo = Column(String, nullable=False)
    autor = Column(String, nullable=False)
    ano_publicacao = Column(Integer)
    isbn = Column(String, unique=True)

    emprestimos = relationship("Emprestimo", back_populates="livro")

    def __repr__(self):
        return f"<Livro(titulo={self.titulo})>"


class Aluno(Base):
    __tablename__ = 'alunos'

    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    matricula = Column(String, unique=True)
    curso = Column(String)

    emprestimos = relationship("Emprestimo", back_populates="aluno")

    def __repr__(self):
        return f"<Aluno(nome={self.nome})>"


class Emprestimo(Base):
    __tablename__ = 'emprestimos'

    id = Column(Integer, primary_key=True)
    aluno_id = Column(Integer, ForeignKey('alunos.id'))
    livro_id = Column(Integer, ForeignKey('livros.id'))
    data_retirada = Column(Date, default=date.today)
    data_devolucao = Column(Date, nullable=True)

    aluno = relationship("Aluno", back_populates="emprestimos")
    livro = relationship("Livro", back_populates="emprestimos")

    def __repr__(self):
        return f"<Emprestimo(aluno={self.aluno.nome}, livro={self.livro.titulo})>"