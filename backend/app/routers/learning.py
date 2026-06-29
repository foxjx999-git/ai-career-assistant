import logging

from fastapi import APIRouter, HTTPException

from app.schemas.learning import(
    LearningEvaluateRequest,
    LearningEvaluateResponse,
    LearningRecordResponse,
    LearningSummaryResponse,
)

from app.services.learning_service import (
    evaluate_learning,
    get_records,
    delete_record,
    generate_summary,
)
logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/learning",
    tags=["learning"],
)

@router.post("/evaluate",response_model= LearningEvaluateResponse,)
def evaluate_learning_api(request: LearningEvaluateRequest):
    return evaluate_learning(request.input_text)

@router.get(
    "/records",
    response_model=list[LearningRecordResponse],
)
def get_learning_records_api():
    return get_records()

@router.delete("/records/{record_id}")
def delete_learning_record_api(record_id: int):
    deleted = delete_record(record_id)

    if not deleted:
        logger.warning(
            "删除学习记录失败，status_code=%s, record_id=%s, detail=%s",
            404,
            record_id,
            "学习记录不存在",
        )
        
        raise HTTPException(
            status_code=404,
            detail="学习记录不存在",
        )
    return {
        "message": "学习记录删除成功",
        "id": record_id,
    }

@router.post(
    "/summary",
    response_model=LearningSummaryResponse,
)
def generate_learning_summary_api():
    try:
        return generate_summary()
    except ValueError as error:
        logger.exception(
            "请求参数错误，status_code=%s, detail=%s",
            400,
            str(error),
        )
        raise HTTPException(
            status_code=400,
            detail=str(error),

        )