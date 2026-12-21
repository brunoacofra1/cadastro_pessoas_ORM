from pessoa import Pessoa
from peewee import DatabaseError
class PessoaRepository:
    def cadastrar(self,nome,altura,peso):
        try:
            Pessoa.create(cad_nome=nome,cad_altura=altura,cad_peso=peso)
            return "Cadastro Realizado com sucesso"
        except DatabaseError as e:
            return f'Erro {e}'
    def listar(self):
        try:
            lista = Pessoa.select()
        except DatabaseError as e:
            return f'Erro {e}'
        return lista