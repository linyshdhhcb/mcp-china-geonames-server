# mcp-china-geonames-server

 中国国家地名信息库 MCP 服务器

## 简介

这是一个 Model Context Protocol (MCP) 服务器实现，用于访问中国·国家地名信息库。它使 AI 助手能够查询中国的行政区划和地名数据。

## 功能特性

- **行政区划搜索** - 按年份和深度级别查询行政区划
- **地名搜索** - 按名称搜索地名，支持筛选条件
- **地名详情获取** - 获取指定地名的详细信息
- **同名区划统计** - 按行政区划统计同名地名数量
- **同名类别统计** - 按地名类别统计同名地名数量
- **同音区划统计** - 按行政区划统计同音地名数量
- **同音类别统计** - 按地名类别统计同音地名数量

## 安装

```bash
pip install -r requirements.txt
```

## 使用方法

```bash
python server.py
```

## API 端点

| 功能函数 | 端点 | 请求方法 |
|----------|------|----------|
| search_administrative_division | /xzqh/getList | GET |
| search_place_name | /stname/listPub | GET |
| get_place_details | /stname/detailsPub | POST |
| count_same_name_by_division | /datastatis/GroupCountNameByCode | GET |
| count_same_name_by_type | /datastatis/GroupCountNameByType | GET |
| count_same_pinyin_by_division | /datastatis/GroupCountPinyinByCode | GET |
| count_same_pinyin_by_type | /datastatis/GroupCountPinyinByType | GET |

## 数据来源

- **基础 URL**: https://dmfw.mca.gov.cn/9095
- **坐标系**: CGCS2000（2000国家大地坐标系）

## 开源协议

MIT License

## 作者信息

- **作者**: linyi
- **邮箱**: jingshuihuayue@qq.com

## 仓库地址

https://github.com/linyshdhhcb/mcp-china-geonames-server
