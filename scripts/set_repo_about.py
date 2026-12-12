"""批量设置仓库 About（description / homepage / topics）。

凭据从本机 git credential manager 读取，不落盘、不打印。
"""
import json
import subprocess
import urllib.request

REPOS = {
    "contract-archive-workflow": {
        "description": "本地化文档归档与合规预检工作流：OCR + 本地 LLM Structured Output + 确定性规则校验 + Human-in-the-Loop 复核 + 离线评测（脱敏复现版）",
        "homepage": "https://github.com/zxh-350/contract-archive-workflow",
        "topics": ["ai-agent", "llm-workflow", "structured-output", "fastapi",
                   "ollama", "evaluation", "human-in-the-loop", "python"],
    },
    "sku-media-pipeline": {
        "description": "多模态素材匹配与批量上货流水线：规则初筛 + 视觉特征二次匹配 + 置信度人工抽检路由 + FFmpeg 批处理粗剪（脱敏复现版）",
        "homepage": "https://github.com/zxh-350/sku-media-pipeline",
        "topics": ["ai-workflow", "multimodal", "human-in-the-loop", "ffmpeg",
                   "fastapi", "python", "image-matching"],
    },
    "my-portfolio": {
        "description": "个人工程作品集：AI Agent 工作流、C++17 并发组件与算法错题复盘（Astro + React）",
        "homepage": "https://zxh-350.github.io/my-portfolio/",
        "topics": ["portfolio", "astro", "ai-engineering", "algorithms",
                   "concurrency", "typescript"],
    },
}


def token():
    out = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n",
        capture_output=True, text=True, check=True,
    ).stdout
    for line in out.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    raise SystemExit("没有找到 GitHub 凭据")


def call(url, payload, method="PATCH"):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"token {TOKEN}",
            "User-Agent": "zxh-350-setup",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json; charset=utf-8",
        },
        method=method,
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


TOKEN = token()

for name, cfg in REPOS.items():
    base = f"https://api.github.com/repos/zxh-350/{name}"
    try:
        call(base, {
            "description": cfg["description"],
            "homepage": cfg["homepage"],
        })
        # topics 走独立端点
        call(f"{base}/topics", {"names": cfg["topics"]}, method="PUT")
        print(f"OK   {name}")
    except Exception as exc:
        print(f"FAIL {name}: {exc}")
