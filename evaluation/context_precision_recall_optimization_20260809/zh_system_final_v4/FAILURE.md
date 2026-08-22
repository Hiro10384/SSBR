# 中文正式系统性能测评未完成

命令：

```powershell
.\.venv\Scripts\python.exe scripts/evaluation/dual_kb_performance.py `
  --language zh `
  --output-dir evaluation/context_precision_recall_optimization_20260809/zh_system_final_v4
```

结果：失败，未生成 `performance.json`。

索引、向量库、检索和 reranker 均成功加载并运行。远端 `deepseek-v4-flash-0731` 多次返回 HTTP 200 空响应；在两次提供商重试后仍为空，最终 `answer_generator._repair_grounded_answer()` 通过 `llm_client.chat()` 抛出：

```text
RuntimeError: 所有 LLM 提供商都不可用:
deepseek-v4-flash-0731 在 2 次尝试后仍失败: OpenAI 返回空响应
```

同配置的前一次 `zh_system_final_v3` 尝试也以相同原因失败。不得用旧版 `performance.json` 冒充本轮结果。
