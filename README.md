# petro-ptx-modeling · 千界花园 P 系
> [!NOTE]
> **📌 仓库状态** · 🟡 建设中(building) · `Python` · 生成 2026-12-14 · **工程线**

Power-to-X 系统级建模 + 平准成本锚 + 可证伪判据。

## 目录说明

| 目录 | 用途 |
|---|---|
| `tools/` | 原实现 `tools/lcox.py`（蒙特卡洛，固定种子，报 p10/p50/p90）与 `repro_independent.py`（Halton 低差异序列独立复算） |
| `data/` | 占位参数 `params.example.json` 与运行输出 / 独立复算输出 |
| `evidence/` | 五级证据记录（JSON，带可复算锚点） |
| `docs/` | 复用矩阵 |
| `templates/` | 能源化工域模板：预注册、对照设计、失效模式、数据纪律、阶段门评审 |

## 复现命令

```bash
# 两个脚本都只依赖标准库、固定种子
python3 tools/lcox.py
python3 tools/repro_independent.py
# 结果对照：evidence/LCOX-0001.evidence.json（numerically_reproduced）
```

未在本机验证：无。
