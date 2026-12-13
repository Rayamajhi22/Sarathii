from app.database import SessionLocal
from app.services.embedding_indexer import index_all_data


def main():
    db = SessionLocal()

    try:
        index_all_data(db)
        print("Embedding indexing completed successfully.")

    except Exception as e:
        db.rollback()
        print("Error while indexing data:")
        print(e)

    finally:
        db.close()


if __name__ == "__main__":
    main()