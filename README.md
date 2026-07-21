# Litemall 接口自动化测试实战

## 项目简介
基于开源电商后台系统 Litemall，从零搭建接口自动化测试框架。覆盖商品查询、商品添加等核心业务场景，实现接口校验 + 数据库落库校验 + 环境自动清理的完整测试闭环。

## 技术栈
语言：Python
核心库：Requests（接口调用）、Pytest（测试框架）、PyMySQL（数据库校验）
辅助工具：UUID（唯一数据构造）

## 项目结构
├── config.py          # 环境配置（URL、账号、超时时间）
├── utils.py           # 登录、请求头封装
├── db_utils.py        # 数据库查询封装（带连接关闭保护）
├── conftest.py        # Pytest Fixture（admin_headers 依赖注入）
├── test_read_goods.py # 商品查询测试（参数化 + 边界值 + 数据库校验）
├── test_create_goods.py # 商品添加测试（冒烟测试 + 数据驱动 + 二次确认删除）
├── requirements.txt   # 项目依赖
└── README.md          # 项目说明