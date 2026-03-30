#!/usr/bin/env node
/**
 * 微信公众号文章数据抓取脚本
 * 使用方法: node scripts/fetch_articles.js "公众号名称" [数量]
 */

const https = require('https');
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const query = args[0] || '鲁大猿';
const limit = parseInt(args[1]) || 50;
const outputFile = args[2] || path.join(__dirname, '../data/articles.json');

console.log(`正在搜索: "${query}"，获取 ${limit} 篇文章...`);

// 搜狗微信搜索 API
const searchUrl = `https://weixin.sogou.com/weixin?type=1&query=${encodeURIComponent(query)}&ie=utf8&w=01019900&dr=1`;

const options = {
  headers: {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
  }
};

function parseArticles(html) {
  const articles = [];
  
  // 匹配文章标题和链接
  const titleRegex = /<a[^>]*class="tit"[^\>]*>([\s\S]*?)<\/a>/g;
  const linkRegex = /href="([^"]+)"/;
  
  // 简化解析 - 实际生产环境需要更复杂的解析逻辑
  // 这里只是演示框架
  
  return articles;
}

function saveResults(articles) {
  const data = {
    query,
    total: articles.length,
    articles,
    fetchedAt: new Date().toISOString()
  };
  
  fs.writeFileSync(outputFile, JSON.stringify(data, null, 2), 'utf-8');
  console.log(`结果已保存到: ${outputFile}`);
  console.log(`共获取 ${articles.length} 篇文章`);
  
  return data;
}

// 使用搜狗微信搜索 API 的替代方案
async function searchWithSogou(query, limit) {
  return new Promise((resolve, reject) => {
    const url = `https://www.sogou.com/web?query=${encodeURIComponent(query)}%20%E5%85%AC%E4%BC%97%E5%8F%B7&_asf=www.sogou.com&_ast=2026&w=01019900&oq=&xiangkong=`;
    
    https.get(url, options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        // 简单解析 - 实际需要更复杂的HTML解析
        console.log(`获取到 HTML 长度: ${data.length}`);
        resolve([]);
      });
    }).on('error', reject);
  });
}

// 主函数
async function main() {
  try {
    // 尝试使用搜狗搜索
    const articles = await searchWithSogou(query, limit);
    
    if (articles.length === 0) {
      console.log('搜索完成，但需要进一步解析。');
    }
    
    saveResults(articles);
  } catch (error) {
    console.error('搜索出错:', error.message);
    process.exit(1);
  }
}

main();
