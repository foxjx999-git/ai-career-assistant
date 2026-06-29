import json
import logging

from openai import OpenAI

from app.core.config import OPENAI_API_KEY, OPENAI_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

logger = logging.getLogger(__name__)

def evaluate_learning_with_ai(input_text: str) -> dict:
    logger.info("开始调用 AI 生成学习评估，model=%s，输入长度=%s", OPENAI_MODEL, len(input_text))
    
    response = client.responses.create(
        model=OPENAI_MODEL,
        input=[
            {
                "role": "system",
                "content": "你是一个 AI 学习就业助手。请根据用户学习情况，评估学习进度、已掌握技能、技能缺口和下一步任务。",
            },
            {
                "role": "user",
                "content": input_text,
            },
        ],
        text={
            "format": {
                "type": "json_schema",
                "name": "learning_evaluation",
                "schema": {
                    "type": "object",
                    "properties": {
                        "progress": {"type": "string"},
                        "skills": {"type": "string"},
                        "gaps": {"type": "string"},
                        "next_tasks": {"type": "string"},
                    },
                    "required":[
                        "progress",
                        "skills",
                        "gaps",
                        "next_tasks"
                    ],
                    "additionalProperties": False,
                },
                "strict": True,
            }
        },
    )

    logger.info("AI 学习评估返回成功")

    return json.loads(response.output_text)


def summarize_learning_records_with_ai(records: list[dict]) -> dict:
    logger.info("开始调用 AI 生成阶段总结，model=%s，历史记录数量=%s", OPENAI_MODEL, len(records))

    records_text = "\n\n".join(
        [
            f"""
时间: {record["created_at"]}
学习情况：{record["input_text"]}
当前进度：{record["progress"]}
已掌握技能：{record["skills"]}
技能缺口：{record["gaps"]}
下一步任务：{record["next_tasks"]}
"""
            for record in records
        ]
    )

    response = client.responses.create(
        model=OPENAI_MODEL,
        input=[
            {
                "role": "system",
                "content": "你是一个 AI 学习就业助手。请根据用户的历史学习记录，生成阶段学习总结、优势、短板、下一阶段计划和作品集包装建议。",
            },
            {
                "role": "user",
                "content": f"以下是用户的历史学习记录：\n{records_text}",
            },
        ],

        text={
            "format": {
                "type": "json_schema",
                "name": "learning_summary",
                "schema": {
                    "type": "object",
                    "properties": {
                        "summary": {"type": "string"},
                        "strengths": {"type": "string"},
                        "weaknesses": {"type": "string"},
                        "next_plan": {"type": "string"},
                        "portfolio_advice": {"type": "string"},
                    },
                    "required": [
                        "summary",
                        "strengths",
                        "weaknesses",
                        "next_plan",
                        "portfolio_advice",
                    ],
                    "additionalProperties": False,
                },
                "strict": True,
            }
        },
    )

    logger.info("AI 阶段总结返回成功")

    return json.loads(response.output_text)