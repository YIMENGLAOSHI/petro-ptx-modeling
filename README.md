# petro-ptx-modeling · 千界花园 P 系
> [!NOTE]
> **📌 仓库状态** · 🟡 草案(proposed, 本地未建仓) · `Python` · 生成 2026-12-14 · **工程线**

Power-to-X 系统级建模 + 平准成本锚 + 可证伪判据。

## 内容
- `tools/lcox.py`：LCOx 蒙特卡洛脚手架（纯 stdlib，固定种子，报 p10/p50/p90 分布）
- `data/params.example.json`：占位参数（**非一手来源**）
- `data/lcox_result.json`：一次真实运行输出
- `evidence/`：五级证据记录（本件已真跑→登记 executed）
- `docs/复用矩阵.md`：外部开源件(PyPSA/BioSTEAM/DWSIM/brightway)

## 复算
```bash
python tools/lcox.py
```
