import { useEffect, useState } from 'react'
import './App.css'
import { 
  evaluateLearning, 
  getLearningRecords,
  deleteLearningRecord,
  generateLearningSummary,
} from './api/learningApi'

function App() {
  const [inputText, setInputText] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const [records, setRecords] = useState([])
  const [recordsLoading, setRecordsLoading] = useState(false)
  const [expandedRecordIds, setExpandedRecordIds] = useState([])

  const [summary, setSummary] = useState(null)
  const [summaryLoading, setSummaryLoading] = useState(false)

  async function handleEvaluate() {
    if (!inputText.trim()) {
      setError('请先输入学习情况')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const data = await evaluateLearning(inputText)
      setResult(data)
      setInputText('')
      setSummary(null)

      const latestRecords = await getLearningRecords()
      setRecords(latestRecords)
    } catch (err) {
      setError('学习评估失败，请检查后端是否正在运行')
    } finally {
      setLoading(false)
    }
  }

  async function handleLoadRecords() {
    setRecordsLoading(true)
    setError('')

    try {
      const data = await getLearningRecords()
      setRecords(data)
    } catch (err) {
      setError('获取历史记录失败，请检查后端是否正在运行')
    } finally {
      setRecordsLoading(false)
    }
  }

  async function handleDeleteRecord(recordId) {
    const confirmed = window.confirm('确定要删除这条学习记录吗？')

    if (!confirmed) {
      return
    }

    setError('')

    try {
      await deleteLearningRecord(recordId)

      setRecords((currentRecords) =>
        currentRecords.filter((record) => String(record.id) !== String(recordId))
      )

      setExpandedRecordIds((currentIds) =>
        currentIds.filter((id) => String(id) !== String(recordId))
      )

      if (result && String(result.id) === String(recordId)) {
        setResult(null)
      }

      setSummary(null)
    } catch (err) {
      console.error('删除学习记录失败：', err)
      setError('删除学习记录失败，请检查后端是否正在运行')
    }
  }

async function handleGenerateSummary() {
  if (records.length === 0) {
    setError('暂无历史学习记录，无法生成阶段总结')
    return
  }

  setSummaryLoading(true)
  setError('')

  try {
    const data = await generateLearningSummary()
    setSummary(data)
  } catch (err) {
    setError('生成阶段总结失败，请检查后端是否正在运行')
  } finally {
    setSummaryLoading(false)
  }
}

    function toggleRecord(recordId) {
      if (expandedRecordIds.includes(recordId)) {
        setExpandedRecordIds(
          expandedRecordIds.filter((id) => id !== recordId)
        )
      } else {
        setExpandedRecordIds([...expandedRecordIds, recordId])
      }
    }

  useEffect(() => {
    handleLoadRecords()
  }, [])

  return (
    <div className="app">
      <h1>AI 学习就业助手</h1>

      <p className="subtitle">
        输入学习情况，获取 AI 进度评估、技能缺口和下一步任务建议。
      </p>

      <div className="card">
        <h2>学习评估</h2>

        <textarea
          value={inputText}
          onChange={(event) => setInputText(event.target.value)}
          placeholder="请输入你最近的学习情况，例如：我今天完成了 FastAPI 路由和 SQLite 保存。"
        />

        <button onClick={handleEvaluate} disabled={loading}>
          {loading ? '评估中...' : '生成学习评估'}
        </button>

        {error && <p className="error">{error}</p>}
      </div>

      {result && (
        <div className="card result">
          <h2>AI 评估结果</h2>

          <p><strong>记录 ID：</strong>{result.id}</p>
          <p><strong>当前进度：</strong>{result.progress}</p>
          <p><strong>已掌握技能：</strong>{result.skills}</p>
          <p><strong>技能缺口：</strong>{result.gaps}</p>
          <p><strong>下一步任务：</strong>{result.next_tasks}</p>
        </div>
      )}

      <div className="card records">
        <h2>历史学习记录（最近 10 条）</h2>

        <button onClick={handleLoadRecords} disabled={recordsLoading}>
          {recordsLoading ? '加载中...' : '查看历史记录'}
        </button>

        {records.length === 0 && !recordsLoading && (
          <p className="empty-text">暂无学习记录</p>
        )}

        {records.length > 0 && (
          <div className="record-list">
            {records.map((record) => (
              <div className="record-item" key={record.id}>
                <p><strong>时间：</strong>{record.created_at}</p>
                <p><strong>学习情况：</strong>{record.input_text}</p>
                <p><strong>下一步任务：</strong>{record.next_tasks}</p>

                

                {expandedRecordIds.includes(record.id) && (
                  <div className="record-detail">
                    <p><strong>当前进度：</strong>{record.progress}</p>
                    <p><strong>已掌握技能：</strong>{record.skills}</p>
                    <p><strong>技能缺口：</strong>{record.gaps}</p>
                  </div>
                )}

                <button
                  className="secondary-button"
                  onClick={() => toggleRecord(record.id)}
                >
                  {expandedRecordIds.includes(record.id) ? '收起详情' : '展开详情'}
                </button>

                <button
                  className="danger-button"
                  onClick={() => handleDeleteRecord(record.id)}
                >
                  删除记录
                </button>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="card summary">
        <h2>阶段学习总结（基于最近 10 条记录）</h2>

        <button onClick={handleGenerateSummary} disabled={summaryLoading || records.length === 0}>
          {summaryLoading ? '生成中...' : '生成阶段总结'}
        </button>

        {records.length === 0 && (
          <p className="empty-text">暂无历史学习记录，无法生成阶段总结</p>
        )}

        {summary && (
          <div className="summary-result">
            <p><strong>阶段总结：</strong>{summary.summary}</p>
            <p><strong>当前优势：</strong>{summary.strengths}</p>
            <p><strong>当前短板：</strong>{summary.weaknesses}</p>
            <p><strong>下一阶段计划：</strong>{summary.next_plan}</p>
            <p><strong>作品集建议：</strong>{summary.portfolio_advice}</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default App