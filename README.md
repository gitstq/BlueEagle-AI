<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

**全球顶尖大模型统一API网关 · 一站式接入所有主流AI模型**
**The Unified API Gateway for All Premium AI Models**

### 💎 0.09x成本 · 1:1充值 · 100%原生官方号池

[![Stars](https://img.shields.io/github/stars/BlueEagle-AI-Gateway/BlueEagle-AI-Gateway?style=social)](https://github.com/BlueEagle-AI-Gateway/BlueEagle-AI-Gateway)
[![Price](https://img.shields.io/badge/倍率-0.09x-blue)](https://ahg.codes)
[![Recharge](https://img.shields.io/badge/充值-1%3A1-green)](https://ahg.codes)
[![Pool](https://img.shields.io/badge/号池-100%25原生官方-orange)](https://ahg.codes)
[![Models](https://img.shields.io/badge/模型-GPT%20%7C%20Claude%20%7C%20Gemini-purple)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/免费测试-注册即送-success)](https://ahg.codes)

---

> 🔥 **充1元 = 1美元官方额度，消耗仅为官方定价的9%**
> 🔥 **Recharge ¥1 = $1 Official Credit, Only 9% of Official Pricing**

**[🌐 官方网站 Official Website](https://ahg.codes)** · **[📝 立即注册 Sign Up Now](https://ahg.codes)**

</div>

---

## 📖 项目简介 | About

**蓝鹰AI网关（BlueEagle AI Gateway）** 是一个面向开发者和企业的高质量AI大模型API中转服务。我们提供统一、稳定、极速的API接口，让您以**极低成本**接入全球顶尖大模型。

**BlueEagle AI Gateway** is a premium AI model API gateway for developers and enterprises. We provide a unified, stable, and ultra-fast API interface, allowing you to access the world's top AI models at an **extremely low cost**.

### 为什么选择蓝鹰？| Why BlueEagle?

| 特性 Feature | 蓝鹰AI网关 BlueEagle | 官方直连 Official | 其他中转 Others |
|:---|:---:|:---:|:---:|
| 💰 价格倍率 Price Rate | **0.09x** | 1.0x | 0.3x~0.8x |
| 💵 充值比例 Recharge Ratio | **1:1** | 1:6~7 | 1:3~5 |
| 🏭 号池质量 Pool Quality | **100%原生官方** | 原生官方 | 混合/共享 |
| 🔄 故障切换 Failover | **毫秒级自动** | ❌ | 手动/无 |
| ⚡ 负载均衡 Load Balance | **多账号智能** | ❌ | 基础 |
| 🔌 接口兼容 API Compatible | **OpenAI兼容** | OpenAI | 部分兼容 |
| 🎁 免费测试 Free Trial | **✅ 注册即送** | ❌ | 部分支持 |
| ⏰ 额度有效期 Credit Validity | **永久有效** | 按月 | 30~90天 |

---

## ✨ 核心优势 | Core Advantages

### 💰 极致性价比 | Ultra Cost-Effective
- **充值比例 1:1**：充1元人民币 = 1美元官方额度，告别汇率差价
- **消耗倍率 0.09x**：仅为官方定价的 **9%**，节省91%成本
- **按量计费**：用多少付多少，额度永久有效、不清零

### 🏭 100%原生官方号池 | 100% Native Official Pool
- 所有API请求均由原生官方账号池直接响应
- **零掺假、零共享、零二次中转**
- 确保模型输出质量与官方完全一致

### ⚡ 企业级稳定性 | Enterprise-Grade Stability
- 多账号智能负载均衡，自动分配最优节点
- 毫秒级自动故障切换，服务可用性 > 99.9%
- 全球CDN加速，低延迟高吞吐

### 🔌 零代码迁移 | Zero-Code Migration
- 完全兼容 OpenAI API 接口规范
- 只需修改 `base_url`，无需改动任何业务代码
- 支持所有主流编程语言和框架

---

## 📋 支持模型 | Supported Models

### 🟢 已上线 | Available Now

| 提供商 Provider | 模型 Models |
|:---|:---|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, o1, o1-mini, o1-pro, o3-mini, DALL·E 3 |
| **Anthropic** | Claude 4 Opus, Claude 4 Sonnet, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus, Claude 3 Sonnet |
| **Google** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro, Gemini 1.5 Flash |
| **Antigravity** | Antigravity 全系列 |

### 🟡 即将上线 | Coming Soon

| 提供商 Provider | 模型 Models |
|:---|:---|
| **DeepSeek** | DeepSeek-V3, DeepSeek-R1 |
| **阿里云 Alibaba** | 通义千问 Qwen 全系列 |
| **Meta** | Llama 3, Llama 3.1 |
| **Mistral** | Mistral Large, Mistral Medium |

> 💡 持续更新中，欢迎注册关注 | Continuously updating, stay tuned!

---

## 🚀 快速开始 | Quick Start

### 前置条件 | Prerequisites

1. 前往 [https://ahg.codes](https://ahg.codes) 注册账号
2. 获取你的 API Key（注册即送免费测试额度）
3. 将 `base_url` 设置为 `https://ahg.codes/v1`

### curl 示例

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello! 请介绍一下蓝鹰AI网关的核心优势。"}
    ],
    "temperature": 0.7
  }'
```

### Python 示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "请介绍一下蓝鹰AI网关的核心优势。"}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
```

### Node.js 示例

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseURL: 'https://ahg.codes/v1'
});

async function main() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: '请介绍一下蓝鹰AI网关的核心优势。' }
    ],
    temperature: 0.7
  });

  console.log(response.choices[0].message.content);
}

main();
```

### 流式输出示例 (Streaming)

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

stream = client.chat.completions.create(
    model="claude-4-sonnet",
    messages=[
        {"role": "user", "content": "写一首关于AI的诗"}
    ],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="")
```

> 📁 更多示例请查看 [`examples/`](./examples) 目录

---

## 💰 充值与计费 | Pricing & Billing

### 计费说明 | How Billing Works

| 项目 Item | 说明 Description |
|:---|:---|
| 充值比例 Recharge Ratio | **1元人民币 = 1美元官方额度** |
| 消耗倍率 Usage Rate | **0.09x（官方定价的9%）** |
| 计费方式 Billing | 按量计费 Pay-as-you-go |
| 额度有效期 Validity | **永久有效，不清零** |
| 最低充值 Minimum | 低门槛，人人可用 |

### 💡 费用对比示例 | Cost Comparison Example

以调用 **GPT-4o** 为例（假设官方价格 $5/1M tokens）：

| 平台 Platform | 1M tokens 费用 Cost |
|:---|:---|
| OpenAI 官方 Official | $5.00 (≈¥36) |
| 其他中转 Other Proxies | $1.50~$4.00 (≈¥11~¥29) |
| **蓝鹰AI网关 BlueEagle** | **$0.45 (≈¥0.45)** |

> 🎉 通过蓝鹰，同样的调用仅需 **不到5毛钱人民币**！

---

## ⚔️ 竞品对比 | Competitive Comparison

| 对比维度 Dimension | 蓝鹰AI网关 BlueEagle | OpenRouter | API2D | OneAPI |
|:---|:---:|:---:|:---:|:---:|
| 充值比例 Recharge | **1:1** | 1:7+ | 1:5 | 自建 |
| 实际成本 Real Cost | **0.09x** | 0.7x~1x | 0.5x~0.8x | 取决于源 |
| 号池质量 Pool Quality | **100%官方** | 混合 | 混合 | 自建 |
| 故障切换 Failover | **✅ 自动** | ❌ | ❌ | 需配置 |
| 免费测试 Free Trial | **✅** | ✅ | ❌ | ❌ |
| Claude支持 | **✅ 全系列** | ✅ | 部分 | 取决于源 |
| Gemini支持 | **✅ 全系列** | ✅ | ❌ | 取决于源 |

---

## 📞 联系与支持 | Contact & Support

- 🌐 **官方网站 Website**：[https://ahg.codes](https://ahg.codes)
- 📧 **邮箱 Email**：support@ahg.codes
- 💬 **注册即送测试额度 Sign up for free credits**：[https://ahg.codes](https://ahg.codes)

---

## ⚠️ 免责声明 | Disclaimer

本项目仅提供API中转服务，所有模型输出内容由各AI模型提供商（OpenAI、Anthropic、Google等）独立生成。使用者应遵守当地法律法规，不得将本服务用于任何违法违规用途。本服务不对模型输出的准确性、完整性或适用性做出任何保证。

This project provides API relay services only. All model output content is independently generated by respective AI model providers (OpenAI, Anthropic, Google, etc.). Users must comply with local laws and regulations and shall not use this service for any illegal purposes. This service makes no warranties regarding the accuracy, completeness, or suitability of model outputs.

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个Star！**
**If this project helps you, please give it a Star! ⭐**

**[🌐 访问官网 Visit Website](https://ahg.codes)**

</div>
