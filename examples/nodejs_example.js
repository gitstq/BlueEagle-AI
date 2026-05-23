/**
 * 蓝鹰AI网关 (BlueEagle AI Gateway) - Node.js 示例
 * 官方网站: https://ahg.codes
 */

import OpenAI from 'openai';

// 初始化客户端 - 只需修改 baseURL 即可零代码迁移
const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',           // 替换为你的蓝鹰API Key
  baseURL: 'https://ahg.codes/v1'   // 蓝鹰AI网关地址
});

// 基础对话示例
async function basicChat() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: 'Hello! 请介绍一下蓝鹰AI网关的核心优势。' }
    ],
    temperature: 0.7
  });

  console.log('回复:', response.choices[0].message.content);
  console.log('Token用量:', response.usage);
}

// 流式输出示例
async function streamingChat() {
  process.stdout.write('流式输出: ');
  const stream = await client.chat.completions.create({
    model: 'claude-4-sonnet',
    messages: [
      { role: 'user', content: '写一首关于AI的短诗' }
    ],
    stream: true
  });

  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content || '';
    process.stdout.write(content);
  }
  console.log();
}

// 查询可用模型列表
async function listModels() {
  const models = await client.models.list();
  console.log('可用模型列表:');
  models.data.forEach(model => {
    console.log(`  - ${model.id}`);
  });
}

// 主函数
async function main() {
  console.log('='.repeat(50));
  console.log('🦅 蓝鹰AI网关 Node.js SDK 示例');
  console.log('='.repeat(50));

  // 请先替换 YOUR_API_KEY 为你的实际API Key
  // 获取API Key: https://ahg.codes

  await basicChat();
  console.log();
  await streamingChat();
}

main().catch(console.error);
