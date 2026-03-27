from mdt import *
from cb import *
from id import *

aluno = session.query(Aluno).filter_by(nome="João Silva").first()

for emp in aluno.emprestimos:
    print(emp.livro.titulo)

livro = session.query(Livro).filter_by(titulo="Python para Iniciantes").first()

for emp in livro.emprestimos:
    print(emp.aluno.nome)

emprestimos_abertos = session.query(Emprestimo).filter(Emprestimo.data_devolucao == None).all()

for emp in emprestimos_abertos:
    print(emp.livro.titulo, "-", emp.aluno.nome)

from sqlalchemy import func

resultados = (
    session.query(Aluno.nome, func.count(Emprestimo.id))
    .join(Emprestimo)
    .group_by(Aluno.id)
    .all()
)

for nome, total in resultados:
    print(nome, total)