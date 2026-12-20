from peewee import DecimalField,AutoField,Model,SqliteDatabase,CharField
db = SqliteDatabase("cadastro.db")
class Pessoa(Model):
    cad_codigo = AutoField()
    cad_nome = CharField(max_length=50,null=False,unique=True)
    cad_peso = DecimalField()
    cad_altura = DecimalField()
    class Meta:
        database = db
        table_name = "cadastros"