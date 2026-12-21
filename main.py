from pessoa import Pessoa,db
from pessoa_repository import PessoaRepository
import funcoes
from os import system
def main():
    repository = PessoaRepository()
    db.connect(reuse_if_open=True)
    db.create_tables([Pessoa],safe=True)
    while True:
        system("cls")
        print("________________________________")
        print("|1 - Cadastrar                 |")
        print("|2 - Listar cadastros          |")
        print("|3 - Sair                      |")
        print("--------------------------------")
        escolha = input('Digite uma opcao acima:')
        escolha = funcoes.escolha_usuario(escolha)
        if escolha == 1:
            nome = input("nome:").strip()
            altura = input("altura:").strip()
            peso = input("peso:").strip()
            resposta = repository.cadastrar(nome,altura,peso)
            print(resposta)
            input("Pressione Enter para continuar...")
        elif escolha == 2:
            lista = repository.listar()
            if len(lista) > 0:
                print("Codigo:     Nome:   Peso:     Altura:")
                for a in lista:
                    print(f"|{a.cad_codigo}|{a.cad_nome} |{a.cad_peso}|{a.cad_altura}")
                input("")
            else:
                print("Nenhuma pessoa cadastrada....")
                input("Pressione Enter para continuar....")
        elif escolha == 3:
            break
        else:
            continue
if __name__ == "__main__":
    main()