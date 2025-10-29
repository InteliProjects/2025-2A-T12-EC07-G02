from pymongo import MongoClient

def main():
    try:
        client = MongoClient("mongodb://172.18.0.2:27017/")
        print("Conexão bem-sucedida ao MongoDB!")
        print("Bancos de dados disponíveis:", client.list_database_names())
    except Exception as e:
        print(f"Erro ao conectar ao MongoDB: {e}")


if __name__ == '__main__':
    main()