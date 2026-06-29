import logging

from app.db.learning_repository import (
    create_learning_record,
    get_learning_records,
    delete_learning_record,
)
from app.schemas.learning import (
    LearningEvaluateResponse,
    LearningRecordResponse,
    LearningSummaryResponse,
)

from app.services.ai_service import (
    evaluate_learning_with_ai,
    summarize_learning_records_with_ai,
)

logger = logging.getLogger(__name__)

def evaluate_learning(input_text: str) -> LearningEvaluateResponse:
    logger.info("开始生成学习评估，输入长度=%s", len(input_text))

    ai_result = evaluate_learning_with_ai(input_text)
    progress = ai_result["progress"]
    skills = ai_result["skills"]
    gaps = ai_result["gaps"]
    next_tasks = ai_result["next_tasks"]

    record_id = create_learning_record(
        input_text=input_text,
        progress=progress,
        skills=skills,
        gaps=gaps,
        next_tasks=next_tasks,
    )

    logger.info("学习评估保存成功，record_id=%s", record_id)

    return LearningEvaluateResponse(
        id=record_id,
        input_text=input_text,
        progress=progress,
        skills=skills,
        gaps=gaps,
        next_tasks=next_tasks,
    )

def get_records() -> list[LearningRecordResponse]:
    logger.info("开始查询历史学习记录")

    rows = get_learning_records()

    logger.info("历史学习记录查询完成，数量=%s", len(rows))

    records = []

    for row in rows:
        records.append(
            LearningRecordResponse(
                id=row["id"],
                input_text=row["input_text"],
                progress=row["progress"],
                skills=row["skills"],
                gaps=row["gaps"],
                next_tasks=row["next_tasks"],
                created_at=row["created_at"],
            )
        )

    return records

def  delete_record(record_id: int) -> bool:
    logger.info("开始删除学习记录，record_id=%s", record_id)

    deleted = delete_learning_record(record_id)

    if deleted:
        logger.info("学习记录删除成功，record_id=%s", record_id)
    else:
        logger.warning("学习记录删除失败，记录不存在，record_id=%s", record_id)

    return deleted

def generate_summary() -> LearningSummaryResponse:
    logger.info("开始生成阶段学习总结")

    records = get_learning_records()

    if not records:
        logger.warning("生成阶段总结失败：暂无历史学习记录")

        raise ValueError("暂无历史学习记录，无法生成阶段总结")
    
    logger.info("阶段总结使用历史记录数量=%s", len(records))

    record_dicts = []

    for record in records:
        record_dicts.append(
            {
                "id": record["id"],
                "input_text": record["input_text"],
                "progress": record["progress"],
                "skills": record["skills"],
                "gaps": record["gaps"],
                "next_tasks": record["next_tasks"],
                "created_at": record["created_at"],
            }
        )

    ai_result = summarize_learning_records_with_ai(record_dicts)

    return LearningSummaryResponse(
        summary=ai_result["summary"],
        strengths=ai_result["strengths"],
        weaknesses=ai_result["weaknesses"],
        next_plan=ai_result["next_plan"],
        portfolio_advice=ai_result["portfolio_advice"],
    )