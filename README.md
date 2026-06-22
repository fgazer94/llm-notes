# llm-notes

> 个人 LLM 学习与分享总仓。布道材料、实战手册、模型调研、论文笔记、对外演讲公开版。
> 
> 这是一个**长期维护**的仓库：不追求完整，追求"每次写一点都能沉淀下来"。

---

## 仓定位

- **学习**：把读过的论文、跑过的模型、踩过的坑，写成可复用的笔记
- **分享**：把给客户/团队的布道材料、对外演讲公开版本沉淀下来
- **不做什么**：不追模型排行榜、不做营销、不收敏感客户材料

---

## 目录结构

```
llm-notes/
├── workshops/           # 布道型系列课（按主题组织，含 Session 1/2/3...）
│   └── ai-llm-workshop/ # AI / LLM 认知课（含实战手册）
├── notes/               # 个人学习笔记（不绑定某次 workshop）
│   ├── models/          # 模型调研：DeepSeek、Claude、GPT、GLM、Qwen、Kimi 等
│   ├── papers/          # 论文笔记
│   └── concepts/        # 概念词典（可复用百科条目）
├── hands-on/            # 独立实战手册（可脱离 workshop 单独使用）
├── demos/               # 小型可运行 demo / 代码片段
├── talks/               # 对外演讲材料（仅可公开部分）
└── resources/           # 资源整理：模型生态全览、工具地图、推荐书单
```

---

## 从哪开始读

- 想了解 LLM 全景概念 → [`workshops/ai-llm-workshop/STORYLINE.md`](./workshops/ai-llm-workshop/STORYLINE.md)
- 想动手做点东西 → [`workshops/ai-llm-workshop/session-3-hands-on/README.md`](./workshops/ai-llm-workshop/session-3-hands-on/README.md)
- 想看模型生态全览 → [`workshops/ai-llm-workshop/MODEL-ECOSYSTEM.md`](./workshops/ai-llm-workshop/MODEL-ECOSYSTEM.md)
- 想看概念年表 → [`workshops/ai-llm-workshop/CONCEPT-TIMELINE.md`](./workshops/ai-llm-workshop/CONCEPT-TIMELINE.md)

---

## 版权与引用

本仓库采用**混合许可证**：

- **代码部分**（Skill 源码、脚本、demo）：[MIT License](./LICENSE-MIT)
- **文档部分**（叙事、概念、笔记、PPT 草稿）：[CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)
- **第三方素材**：保留原作者版权，引用时在文件头部或同目录 `ATTRIBUTION.md` 注明出处

**引用第三方材料时遵守**：

1. 注明出处（URL / 作者 / 来源）
2. 不删除原作者署名
3. 若素材许可证要求保留原 license，则随附一份
4. 拿不准是否可公开时，**不放入本仓**

---

## 仓库由来

`workshops/ai-llm-workshop/` 部分内容迁移自 OntoAgent 仓库（AOS）的 `docs/topics/ai-llm-workshop/` 目录，目的是让布道/学习材料与产品代码解耦、独立维护并公开分享。

迁移时**未带入** AOS 的内容：客户定制版 PPT、`_vendor/` 第三方仓库副本、`_archive/` 归档迭代、`ppt/` 旧 catalog 等。这些仍保留在原仓库。

---

## 贡献

这是个人仓，暂不接受 PR。如发现错误，欢迎提 Issue。

---

## License 摘要

| 内容类型 | 许可证 |
|----------|--------|
| 代码（`.py` `.js` `.ts` `.sh` 等） | MIT |
| 文档（`.md` `.html` `.pptx` 草稿等） | CC-BY-4.0 |
| 第三方素材 | 保留原作者许可 |
