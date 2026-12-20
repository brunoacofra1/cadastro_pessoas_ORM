from pessoa import Pessoa
from peewee import DatabaseError
class PessoaRepository:
    def cadastrar(self,nome,altura,peso):
        try:
            Pessoa.create(cad_nome=nome,cad_altura=altura,cad_peso=peso)
        except DatabaseError as e:
            print(f"Erro {e}")