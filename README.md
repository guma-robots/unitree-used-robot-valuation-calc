# Unitree Used Robot Valuation & Rent-vs-Buy Calculator (2026)

<!-- JIFUBAO_TOP_DESK:START -->
> **Direct Hardware & Engineering Desk**: WhatsApp [**`+86 199 0379 9558`**](https://wa.me/8619903799558) | [**Direct Quote & Email Desk**](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_top_r65&utm_campaign=unitree-used-robot-valuation-calc) | CN `400-160-6010` / Used `400-110-1606`
> **New Unitree Export & Event Rental (EXW-DDP, custom quote)**: [**goomrobot.com Wholesale Quote**](https://goomrobot.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top_r65&utm_campaign=unitree-used-robot-valuation-calc) | [**Event Rental**](https://goomrobot.com/en/services/robot-rental.html?utm_source=github&utm_medium=readme_top_r65&utm_campaign=unitree-used-robot-valuation-calc) *(H1-2/H2/H2-X research & static display only; stage choreography uses G1/R1)*
> **48-Pt Inspected Used Unitree Export**: [**JiFuBao (`robotandpet.com`) 48-Pt Video Inspection**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top_r65&utm_campaign=unitree-used-robot-valuation-calc) | [**Unitree Stock Guide**](https://robotandpet.com/guides/brand-unitree.html?utm_source=github&utm_medium=readme_top_r65&utm_campaign=unitree-used-robot-valuation-calc)
> **Custom Dev & Shanghai Showroom**: [**48-Pt Used Unitree Commissioning & Fleet Integration**](https://www.lllrobots.com/cases.html?utm_source=github&utm_medium=readme_top_r65&utm_campaign=unitree-used-robot-valuation-calc) | [**Book Shanghai Showroom Visit**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top_r65&utm_campaign=unitree-used-robot-valuation-calc)

| Quick Spec | Verified Engineering Scope |
|---|---|
| **Target Hardware** | Pre-owned Unitree G1 / Go2 EDU / B2 fleets *(B2/B2-W standard IP67 != B2-Ex)* |
| **Core Stack** | Deterministic residual-condition & BMS valuation tool (custom quote only) |
| **Local Verification** | `python3 -m unittest discover -s tests` |
<!-- JIFUBAO_TOP_DESK:END -->

<!-- R49_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://robotandpet.com/api/v1/assets/real-shots/g1-edu-hz-head.webp" alt="Unitree G1 48-point pre-owned valuation"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-used-robot-valuation-calc">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://robotandpet.com/api/v1/assets/real-shots/unitree-r1-4.webp" alt="Unitree R1 pre-owned residual baseline"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-used-robot-valuation-calc">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-used-robot-valuation-calc">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>git clone https://github.com/guma-robots/unitree-used-robot-valuation-calc.git &amp;&amp; cd unitree-used-robot-valuation-calc &amp;&amp; PYTHONPATH=src python3 -m unittest discover -s tests</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-used-robot-valuation-calc"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-used-robot-valuation-calc"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-used-robot-valuation-calc"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-used-robot-valuation-calc"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R49_2026_VISUAL_HERO:END -->

[![License: MIT](https://img.shields.io/badge/License-MIT-2563EB?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Unit_Tests-8_Passing-16A34A?style=flat-square)](tests/test_valuation_calc.py)
[![Benchmark](https://img.shields.io/badge/Benchmark-2026_212_Models-0F172A?style=flat-square)](https://robotandpet.com/en/)

[English](README.md) | [简体中文](README_zh.md)

Zero-dependency Python 3.10+ CLI that calculates **2026 pre-owned Unitree residual value**, **BMS SOH battery price derating**, **cloud-lock & SDK2 purchase-order risk flags**, and **rent-vs-buy break-even days** across **Go2 Air/Pro/EDU, R1, G1 Basic/EDU, B2, B2-W, and H2**.

## 2026 Reference Residual Table (Source: `robotandpet.com`)

| Model | New MSRP (CNY) | Used Range (CNY) | Grade-A Median (CNY) | Low-Level `unitree_sdk2` |
|---|---|---|---|---|
| **Unitree Go2 Air** | `9,997` | `5,800 – 7,800` | `6,800` | No (Consumer) |
| **Unitree Go2 Pro** | `19,997` | `10,500 – 14,500` | `11,800` | No (Consumer) |
| **Unitree Go2 EDU** | `78,000` | `46,000 – 62,000` | `54,000` | Yes (`EDU`) |
| **Unitree R1 (Base)** | `29,900` | `18,298 – 24,757` | `21,528` | Base No (`EDU` required) |
| **Unitree G1 (23-DoF Basic)** | `85,000` | `56,000 – 71,000` | `62,000` | No (Consumer) |
| **Unitree G1 EDU** | `249,000` | `148,000 – 215,000` | `172,000` | Yes (`EDU`) |
| **Unitree B2** | `299,000` | `208,250 – 281,750` | `245,000` | Yes (Industrial) |
| **Unitree B2-W** | `720,000` | `460,000 – 610,000` | `525,000` | Yes (Industrial) |
| **Unitree H2** | `169,000` | `103,428 – 139,932` | `121,680` | Yes (`H2` / `H2-X`) |

## 30-Second Quickstart

```bash
git clone https://github.com/guma-robots/unitree-used-robot-valuation-calc.git
cd unitree-used-robot-valuation-calc

# Run all 8 unit tests (zero external dependencies)
PYTHONPATH=src python3 -m unittest discover -s tests -v

# List baseline pricing ranges
PYTHONPATH=src python3 -m unitree_valuation_calc.cli list

# Estimate Grade-A G1 EDU vs 45-day project budget
PYTHONPATH=src python3 -m unitree_valuation_calc.cli estimate --model g1-edu --grade A --bms-soh 94 --usage-days 45 --format json
```

## Companion Inspection & Procurement Desks

- **Pre-Owned 48-Pt Inspection & BMS Health CLIs**: [`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli) · [`unitree-battery-bms-health-audit`](https://github.com/guma-robots/unitree-battery-bms-health-audit)
- **Full-Stack Unitree DevKit**: [`guma-unitree-devkit`](https://github.com/guma-robots/guma-unitree-devkit) · [2026 TCO & 48-Pt HF Benchmark](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench)
- **Pre-Owned 48-Pt Video Inspection (JiFuBao / Guangzhou Xiawa Technology Co., Ltd. · 400-110-1606)**: [48-Point Inspection Guide](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-robot-valuation-calc) · [`hello@info.robotandpet.com`](mailto:hello@info.robotandpet.com)
- **New Robot Fleet Quotes (Shanghai GUMA Robotics Co., Ltd. · 400-160-6010)**: [GUMA Robots Contact](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-robot-valuation-calc) · [GoomRobot Export Desk](https://goomrobot.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-used-robot-valuation-calc)
- **2026 Unitree New / Used / Rental Matrix (EN/ZH)**: [docs/COMPARISON_ZH_EN.md](docs/COMPARISON_ZH_EN.md)
