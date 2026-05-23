#!/bin/bash
# 蓝鹰AI网关 (BlueEagle AI Gateway) - curl 示例
# 官方网站: https://ahg.codes

API_KEY="YOUR_API_KEY"  # 替换为你的蓝鹰API Key
BASE_URL="https://ahg.codes/v1"

echo "=========================================="
echo "🦅 蓝鹰AI网关 curl 示例"
echo "=========================================="
echo ""

# 1. 基础对话 - GPT-4o
echo ">>> 1. 基础对话 (GPT-4o)"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello! 请用一句话介绍蓝鹰AI网关。"}
    ],
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || echo "(请安装jq或python3来格式化JSON输出)"

echo ""
echo ""

# 2. Claude 对话
echo ">>> 2. Claude 4 Sonnet 对话"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "claude-4-sonnet",
    "messages": [
      {"role": "user", "content": "用50字以内介绍蓝鹰AI网关的价格优势。"}
    ]
  }' | python3 -m json.tool 2>/dev/null

echo ""
echo ""

# 3. Gemini 对话
echo ">>> 3. Gemini 2.5 Pro 对话"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "What is BlueEagle AI Gateway?"}
    ]
  }' | python3 -m json.tool 2>/dev/null

echo ""
echo ""

# 4. 查询可用模型列表
echo ">>> 4. 查询可用模型列表"
curl -s "$BASE_URL/models" \
  -H "Authorization: Bearer $API_KEY" | python3 -m json.tool 2>/dev/null
