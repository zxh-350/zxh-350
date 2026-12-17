<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-dark.svg" />
    <img src="./assets/card-light.svg" width="94%" alt="zxh_fries@github — 计算机科学与技术大二，做可验证、有护栏的本地化 AI 工作流" />
  </picture>
</p>

<h3 align="center">zxh_fries</h3>

<p align="center">
  计算机科学与技术 · 大二在读 · 寻找 AI 应用 / Agent 开发实习<br />
  关注「可验证、有护栏」的本地化 AI 工作流：Structured Output、确定性规则校验、Human-in-the-Loop 与离线评测。
</p>

<p align="center">
  <a href="https://zxh-350.github.io/my-portfolio/">个人站</a> ·
  <a href="https://zxh-350.github.io/my-portfolio/projects/">项目</a> ·
  <a href="https://zxh-350.github.io/my-portfolio/notes/">算法复盘</a> ·
  <a href="https://zxh-350.github.io/my-portfolio/os/">系统专栏</a> ·
  <a href="https://zxh-350.github.io/my-portfolio/#contact">联系</a>
</p>

## AI Agent 与工作流工程

| 项目 | 架构与工程设计 | 离线评测（合成小样本） |
| --- | --- | --- |
| [合同档案智能归档与合规预检](https://github.com/zxh-350/contract-archive-workflow) | 隐私敏感文档的本地化流程：`ZIP 安全解压 → PDF 文本层/可插拔 OCR → 本地 DeepSeek Structured Output 分类 → 确定性规则引擎校验 → 人工复核队列` | 3 个合成包 / 11 份文档 · 分类 11/11 · 异常召回 4/4 · 5 项单测（含 Zip Slip 防护） |
| [手办电商素材匹配与批量上货](https://github.com/zxh-350/sku-media-pipeline) | 混乱命名的多模态批处理：`规则初筛 → 关键帧视觉特征（直方图 + dHash）二次匹配 → 置信度阈值路由 → FFmpeg 粗剪与风控导出` | 6 组合成样例 · Top-1 6/6 · 粗剪 6/6 · 2 项单测 |

> 两个仓库都是**脱敏复现版**：样例由脚本合成，不含真实企业数据。评测指标来自仓库内的 `scripts/run_eval.py`，样本量见上表。

**Agent 工程上踩到的四个点**（也是这两个项目真正练到的）：

- **Structured Output**：分类走 JSON Schema 校验 + 失败重试，schema 不合规不往下游传。
- **Deterministic Guardrails**：金额一致性、日期先后、附件引用完整性这类规则用代码硬判，不交给模型。
- **Human-in-the-Loop**：低置信度与规则冲突的条目进 `pending_review` 队列，最终结论由人点击确认。
- **Offline Eval**：两个仓库都有独立的评测脚本，跑合成基准出准确率 / 召回率，改动前后可比。

## 系统、约束求解、并发与可视化工具

| 项目 | 做什么 | 可核对的部分 |
| --- | --- | --- |
| [多岗位排班约束求解与回归校验](https://zxh-350.github.io/my-portfolio/projects/csp-shift-scheduler/) | 77 人 × 3 类岗位 × 17 周脱敏排班工具；13 条规则拆为 CSP 硬约束与公平性评分，MRV 回溯剪枝 | 单周耗时 2–3h → 分钟级 · 独立回归校验 0 硬约束冲突 · 18 版迭代 |
| [并发实验：从崩溃到 97% CPU](https://zxh-350.github.io/my-portfolio/projects/concurrency-lab/) | 两个线程共享一个 deque 的逐步排错实验；报错原文与采样数据都留着 | 8 次跑崩 6 次 · TSan 12 条警告 → 0 条 · 忙等线程 CPU 97.5% |
| [C++17 线程池与阻塞队列](https://zxh-350.github.io/my-portfolio/projects/cpp-thread-pool/) | 有界阻塞队列 + 由它搭出的线程池；锁、条件变量手写，关闭语义与背压各自处理 | 10 组单元测试 · ThreadSanitizer 无报告 · 串并行结果一致性校验 |
| [销量回归与预测区间](https://zxh-350.github.io/my-portfolio/projects/ci-pi-demo/) | 40 商品 × 26 周面板回归，区分 CI / PI 并补残差诊断 | CI 宽 11.25 · PI 宽 148.24 · 残差诊断三联图 |
| [AlgoLens](https://zxh-350.github.io/my-portfolio/projects/algo-lens/) | 对拍反例步进演示器，违规由事件数据实时算出 | 5 类事件 · 28 步 trace · 4 次违规定位到具体步 |

## 工程栈

- **AI / Agent Workflow**：Python、FastAPI、Ollama / DeepSeek、Pydantic / JSON Schema、OCR、规则护栏、离线评测
- **系统与前端**：C++17（并发、CMake、TSan）、CSP 搜索剪枝、TypeScript、React、Astro、FFmpeg

## 最近的算法复盘

| 日期 | 题目 | 一句话错因 |
| --- | --- | --- |
| 2026-10-18 | [车站分级](https://zxh-350.github.io/my-portfolio/notes/20261018-station-grading-virtual-node/) | 嵌套建边 2.5 亿条边 MLE；先压常数通过，再上虚拟站点降到 200 万 |
| 2026-10-17 | [一次 MLE 的复盘](https://zxh-350.github.io/my-portfolio/notes/20261017-mle-prefix-sums-review/) | 把 n(n+1)/2 个数真的开成数组，n=2e5 时要 160 GB |
| 2026-02-02 | [Dijkstra 过期堆记录](https://zxh-350.github.io/my-portfolio/notes/dijkstra-stale-heap-entry/) | 惰性删除的堆里躺着过期状态，弹出时不核对就拿来松弛 |

[全部 5 篇 →](https://zxh-350.github.io/my-portfolio/notes/)

## 在写

Agent 工作流的失败模式清单；并发组件的边界用例；算法复盘按题补，不保证频率。

---

<sub>顶部卡片由 <code>scripts/build_card.py</code> 生成，数据每天由 GitHub Actions 刷新。</sub>
