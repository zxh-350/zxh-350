<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-dark.svg" />
    <img src="./assets/card-light.svg" width="94%" alt="zxh_fries@github — neofetch：像素薯条形象，计算机科学与技术大二，在写并发实验与算法复盘" />
  </picture>
</p>

<h3 align="center">zxh_fries</h3>

<p align="center">
  计算机科学与技术 · 大二<br />
  算法题的错误复盘，和几个自己会用的工具。都以能跑、有测试、局限写清楚为准。
</p>

<p align="center">
  <a href="https://zxh-350.github.io/my-portfolio/">站点</a> ·
  <a href="https://zxh-350.github.io/my-portfolio/projects/">作品</a> ·
  <a href="https://zxh-350.github.io/my-portfolio/notes/">笔记</a> ·
  <a href="https://github.com/zxh-350?tab=repositories">仓库</a>
</p>

## 作品

| 项目 | 做什么 | 可核对的部分 |
| --- | --- | --- |
| [并发实验：从崩溃到 97% CPU](https://zxh-350.github.io/my-portfolio/projects/concurrency-lab/) | 两个线程共享一个 deque 的逐步实验；报错原文与采样数据都留着 | 8 次跑崩 6 次 · TSan 12 条警告 → 0 条 · 忙等线程 CPU 97.5% |
| [C++17 线程池与阻塞队列](https://zxh-350.github.io/my-portfolio/projects/cpp-thread-pool/) | 有界阻塞队列 + 由它搭出的线程池；锁、条件变量手写 | 10 组单元测试 · ThreadSanitizer 无报告 · 10000 任务 / 16 线程 15.29x |
| [销量回归与预测区间](https://zxh-350.github.io/my-portfolio/projects/ci-pi-demo/) | 40 商品 × 26 周面板回归；CI 与 PI 分开算 | CI 宽 11.25 · PI 宽 148.24 · 残差诊断三联图 |
| [AlgoLens](https://zxh-350.github.io/my-portfolio/projects/algo-lens/) | 对拍反例的步进演示；违规由事件数据算出 | 5 类事件 · 28 步 trace · 4 次违规定位到具体步 |

## 最近的复盘

| 日期 | 题目 | 一句话 |
| --- | --- | --- |
| 2026-10-18 | [车站分级](https://zxh-350.github.io/my-portfolio/notes/20261018-station-grading-virtual-node/) | 嵌套建边 2.5 亿条边上 MLE；先压常数通过，再上虚拟站点降到 200 万 |
| 2026-10-17 | [一次 MLE 的复盘](https://zxh-350.github.io/my-portfolio/notes/20261017-mle-prefix-sums-review/) | 把 n(n+1)/2 个数真的开成数组，n=2e5 时要 160 GB |
| 2026-02-02 | [Dijkstra 过期堆记录](https://zxh-350.github.io/my-portfolio/notes/dijkstra-stale-heap-entry/) | 惰性删除的堆里躺着过期状态，弹出时不核对就拿来松弛 |

[全部 5 篇 →](https://zxh-350.github.io/my-portfolio/notes/)

## 用的

`C++17` · `TypeScript` · `Python` · `Astro` / `Tailwind CSS`

## 在写

并发组件的边界用例；算法复盘按题补，不保证频率。

---

<sub>卡片由 <code>scripts/build_card.py</code> 生成：ASCII 形象、字体和数据都在仓库里，数字每天由 Actions 刷新。</sub>
