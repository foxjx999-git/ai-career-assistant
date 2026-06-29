const API_BASE_URL = "http://127.0.0.1:8000"


async function handleResponse(response, defaultErrorMessage) {
  if (!response.ok) {
    const errorData = await response.json().catch(() => null)

    throw new Error(
      errorData?.detail || defaultErrorMessage
    )
  }

  return response.json()
}


export async function evaluateLearning(inputText) {
    const response = await fetch(`${API_BASE_URL}/api/learning/evaluate`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            input_text: inputText,
        }),
    })

    return handleResponse(response, '学习评估请求失败')
}

export async function getLearningRecords() {
    const response = await fetch(`${API_BASE_URL}/api/learning/records`)

    return handleResponse(response, '获取历史记录失败')
}

export async function deleteLearningRecord(recordId) {
    const response = await fetch(`${API_BASE_URL}/api/learning/records/${recordId}`,{
        method: 'DELETE',
    })
    
    return handleResponse(response, '删除学习记录失败')
}

export async function generateLearningSummary() {
    const response = await fetch(`${API_BASE_URL}/api/learning/summary`, {
        method: 'POST',
    })

    return handleResponse(response, '生成阶段总结失败')
}