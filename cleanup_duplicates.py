from app.database import SessionLocal
from app.models.knowledge_embedding import KnowledgeEmbedding
from sqlalchemy import func


db = SessionLocal()

try:
    groups = (
        db.query(
            KnowledgeEmbedding.source_type,
            KnowledgeEmbedding.source_id,
            func.min(KnowledgeEmbedding.id).label("keep_id"),
            func.count(KnowledgeEmbedding.id).label("count")
        )
        .group_by(
            KnowledgeEmbedding.source_type,
            KnowledgeEmbedding.source_id
        )
        .having(
            func.count(KnowledgeEmbedding.id) > 1
        )
        .all()
    )

    deleted = 0

    for source_type, source_id, keep_id, count in groups:

        duplicates = (
            db.query(KnowledgeEmbedding)
            .filter(
                KnowledgeEmbedding.source_type == source_type,
                KnowledgeEmbedding.source_id == source_id,
                KnowledgeEmbedding.id != keep_id
            )
            .all()
        )

        for duplicate in duplicates:
            db.delete(duplicate)
            deleted += 1

    db.commit()

    print("==========================================")
    print("Duplicate cleanup completed.")
    print("Duplicate records deleted:", deleted)
    print("==========================================")

except Exception as e:
    db.rollback()
    print("ERROR:")
    print(e)

finally:
    db.close()