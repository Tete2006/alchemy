from mdt import *
from cb import *

aluno1 = Aluno(nome="João Silva", matricula="2021001", curso="Engenharia")
aluno2 = Aluno(nome="Maria Souza", matricula="2021002", curso="Direito")
aluno3 = Aluno(nome="Carlos Lima", matricula="2021003", curso="Computação")

livro1 = Livro(titulo="Python para Iniciantes", autor="Autor A", ano_publicacao=2020, isbn="111")
livro2 = Livro(titulo="Banco de Dados Avançado", autor="Autor B", ano_publicacao=2018, isbn="222")
livro3 = Livro(titulo="Algoritmos e Estruturas", autor="Autor C", ano_publicacao=2021, isbn="333")

session.add_all([aluno1, aluno2, aluno3, livro1, livro2, livro3])
session.commit()

emp1 = Emprestimo(aluno=aluno1, livro=livro1, data_retirada=date(2024, 1, 10))
emp2 = Emprestimo(aluno=aluno1, livro=livro2, data_retirada=date(2024, 2, 5), data_devolucao=date(2024, 2, 20))
emp3 = Emprestimo(aluno=aluno2, livro=livro1, data_retirada=date(2024, 3, 1))

session.add_all([emp1, emp2, emp3])
session.commit()