from pessoa import Pessoa,db
from pessoa_repository import PessoaRepository
def main():
    repository = PessoaRepository()
    db.connect(reuse_if_open=True)
    db.create_tables([Pessoa],safe=True)

    nome = input("nome:").strip()
    altura = input("altura:").strip()
    peso = input("peso:").strip()
    
    repository.cadastrar(nome,altura,peso)
if __name__ == "__main__":
    main()