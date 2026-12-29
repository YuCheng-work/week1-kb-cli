# Week 1 Python Starter

零基础第一周练习仓库：**命令行知识库检索器**。只需要 Python 标准库，不需要安装第三方包。

## 目录

```text
week1-python-starter/
├── day1/
│   ├── hello.example.py       # Day 1 参考示例
│   └── practice.example.py    # Day 1 input 练习参考
├── week1_project/
│   ├── data/faq.json          # 10 条售后知识文档
│   ├── kb_search.py           # 你要实现的 4 个函数
│   ├── run.py                 # 交互式命令行入口
│   └── tests/test_kb_search.py
├── selfcheck.py               # 自测脚本
├── .gitignore
└── README.md
```

## 快速开始

要求：Python 3.10 或更高版本；Git（Day 1 推送 GitHub 时用）。

```powershell
cd $HOME\code\week1-kb-cli
python selfcheck.py day1
```

Day 1 需要你亲手创建 `day1/hello.py` 和 `day1/practice.py`，不要直接复制示例文件。

完成小项目实现后运行：

```powershell
python selfcheck.py project
cd week1_project
python run.py
python -m unittest discover -s tests -v
cd ..
python selfcheck.py all
```

## 小项目目标

输入一个中文问题，程序从 `data/faq.json` 中找出最相关的 3 条知识；没有相关内容时提示转人工。

需要实现：

- `load_docs(path)`：读取 JSON 文档；
- `tokenize(text)`：英文/数字按词切分，中文按相邻两字切分；
- `search(docs, query, top_k=3)`：按重合的 token 数量打分，降序返回；
- `build_answer(results)`：没有结果时提示转人工，有结果时输出标题、相关度和摘要。

## Git 提交

```powershell
git init
git add .
git commit -m "Day 1: setup and first program"
git branch -M main
git remote add origin https://github.com/你的用户名/week1-kb-cli.git
git push -u origin main
```

如果遇到问题，先看《第一周保姆级计划.md》的“Day 1 报错对照表”，不要直接把报错截图发给别人求答案。
