# 宇树二手机器人残值估价与租买盈亏计算器（2026 CLI）

<!-- JIFUBAO_TOP_DESK:START -->
> **采购二手宇树 G1 / Go2 / B2 需要 48 项实拍验机视频或实时报价单？** 查看 [**机复宝 48 项验机与实时残值 (`robotandpet.com` · 400-110-1606)**](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-used-robot-valuation-calc) · WhatsApp [`+86 199 0379 9558`](https://wa.me/8619903799558?text=%E4%BD%A0%E5%A5%BD%EF%BC%8C%E6%88%91%E5%9C%A8GitHub%E7%9C%8B%E5%88%B0unitree-used-robot-valuation-calc%EF%BC%8C%E6%83%B3%E5%92%A8%E8%AF%A2%E4%BA%8C%E6%89%8B%E5%AE%87%E6%A0%9148%E9%A1%B9%E9%AA%8C%E6%9C%BA%E4%B8%8E%E6%8A%A5%E4%BB%B7) · [`hello@info.robotandpet.com`](mailto:hello@info.robotandpet.com?subject=Unitree+Valuation+48pt+Quote)
> **全新宇树 R1 / G1 / Go2 采购与出口报关（上海鼓马机器人 · 400-160-6010）**：[**官网联系报价 (`lllrobots.com`)**](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-used-robot-valuation-calc) · [**机复宝二手行情库**](https://robotandpet.com/?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-used-robot-valuation-calc) · [`hi@lllrobots.com`](mailto:hi@lllrobots.com?subject=Unitree+New+Fleet+Quote)
<!-- JIFUBAO_TOP_DESK:END -->

[English](README.md) | [简体中文](README_zh.md)

纯 Python 3.10+ 标准库实现的离线计算工具，基于 `robotandpet.com` 公开参考行情，支持核算 **宇树 Go2 Air/Pro/EDU、R1、G1 基础版/EDU、B2、B2-W、H2** 的二手残值、**BMS 电芯健康度（SOH < 92%）折价**、**云端未解绑与消费版 SDK2 锁死拦截提示**，以及 **短租 vs 买二手回本天数**。

## 2026 参考行情对照表（数据基线：`robotandpet.com`）

| 型号 | 全新参考价（元） | 二手参考区间（元） | A 级中位价（元） | 低层 `unitree_sdk2` |
|---|---|---|---|---|
| **宇树 Go2 Air** | `9,997` | `5,800 – 7,800` | `6,800` | 否（消费版） |
| **宇树 Go2 Pro** | `19,997` | `10,500 – 14,500` | `11,800` | 否（消费版） |
| **宇树 Go2 EDU** | `78,000` | `46,000 – 62,000` | `54,000` | 是（`EDU` 科研版） |
| **宇树 R1（基础版）** | `29,900` | `18,298 – 24,757` | `21,528` | 基础版否（需 `EDU`） |
| **宇树 G1（23-DoF 基础版）** | `85,000` | `56,000 – 71,000` | `62,000` | 否（消费版） |
| **宇树 G1 EDU** | `249,000` | `148,000 – 215,000` | `172,000` | 是（`EDU` 科研版） |
| **宇树 B2** | `299,000` | `208,250 – 281,750` | `245,000` | 是（工业级） |
| **宇树 B2-W** | `720,000` | `460,000 – 610,000` | `525,000` | 是（工业级轮足） |
| **宇树 H2** | `169,000` | `103,428 – 139,932` | `121,680` | 是（`H2` / `H2-X`） |

## 快速使用（零第三方依赖）

```bash
git clone https://github.com/guma-robots/unitree-used-robot-valuation-calc.git
cd unitree-used-robot-valuation-calc

# 运行全部 8 项单元测试
PYTHONPATH=src python3 -m unittest discover -s tests -v

# 列出全部型号参考价
PYTHONPATH=src python3 -m unitree_valuation_calc.cli list

# 测算 G1 EDU（A 级、BMS SOH 94%、项目周期 45 天）的租买盈亏
PYTHONPATH=src python3 -m unitree_valuation_calc.cli estimate --model g1-edu --grade A --bms-soh 94 --usage-days 45 --format json
```

## 配套验机工具与双品牌服务台

- **48 项验机与电池诊断工具**：[`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli) · [`unitree-battery-bms-health-audit`](https://github.com/guma-robots/unitree-battery-bms-health-audit)
- **二手 48 项验机与回收/租赁估价（机复宝 · 广州夏蛙科技有限公司 · `400-110-1606`）**：[48 项视频验机指南](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-used-robot-valuation-calc) · [HF 48 项估值数据集](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench)
- **全新宇树整机采购与商演/实验室交付（上海鼓马机器人有限公司 · `400-160-6010`）**：[官网报价入口](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-used-robot-valuation-calc) · [外贸站](https://goomrobot.com/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-used-robot-valuation-calc)
- **2026 宇树全系新机/二手/租赁实测对比表（EN/中文）**: [docs/COMPARISON_ZH_EN.md](docs/COMPARISON_ZH_EN.md)
