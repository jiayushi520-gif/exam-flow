# Exam Flow · 跨课程复习 Skill

把课程资料整理为离线练习页、Anki 双面卡和默写母版。适合期末冲刺、自学和资格考试。网页无需服务器。

## 在 Codex 中使用

将本仓库克隆到 ~/.codex/skills/exam-flow 后开启新会话。

```sh
git clone https://github.com/jiayushi520-gif/exam-flow.git ~/.codex/skills/exam-flow
```

> $exam-flow 根据我提供的目录和讲义建题库，老师划定题单独列出。保留出处，标出冲突。生成网页、双面卡、默写母版。根据考试时间和空闲时段另附复习日历。

## 本地试跑

在仓库目录使用 Python 3.9+，仅需标准库。输出目录须为新目录。

```sh
python3 scripts/build.py examples/demo.json review
```

- 打开 review/index.html，按章刷题或随机抽测。多选须完全匹配。主观题先口述，翻面后自评。更换题库或浏览器可能重置错题。
- 将 review/anki.txt 导入 Anki 基础型，选择制表符及 HTML。仅导出主观题。
- 把 review/默写.txt 粘贴进备忘录，复制空白原件后作答。每行答案对应一处留白。
- 文档识别、语义去重和日历编排由使用 Skill 的智能助手完成。脚本只处理已整理 JSON，不连接账号。

## 数据格式

见 [示例](examples/demo.json)。支持数组或含 rows 的对象。题型为单选、多选、判断、简答、论述、案例分析、名词解释、填空。选项按 A 至 Z 排列，判断也用字母答案。相同题干按空白和末尾问号规范化，冲突停止构建。

公开仓库只放虚构样题。实际课程文件和生成结果请放仓库外，网页内含完整答案。
