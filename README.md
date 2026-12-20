# X-T2 二级 FX 菜单 / X-T2 FX Secondary Menu

给 Fujifilm X-T2（固件 4.41）增加 29 档胶片模拟，并把 COLOR CHROME
FX BLUE 做进胶片直选层的右键二级菜单。只从 SD 卡启动，**不刷机身
固件、不写机内存储**；拔卡正常开机即回原厂 15 档。

29 film simulations for the Fujifilm X-T2 (firmware 4.41), with COLOR
CHROME FX BLUE as a right-key secondary menu in the direct
film-selection layer. SD-card boot only: **internal firmware is never
flashed or written**; booting without the card returns to stock.

## 功能 / Features

- 29 档：原厂 15 档全部保留 + 新增 14 档；保留值 20–23 不占用。
  29 films: all 15 stock films kept + 14 added; reserved values
  20–23 never assigned.
- **FX 蓝右键二级菜单**：直选层高亮富士彩色档按右键，展开
  关/弱/强（不进 I.Q.），上下即时应用，左键返回。每档强度在
  本次开机内单独记忆，关机默认关；I.Q. 里同步显示。
  **FX Blue right-key secondary menu** on every Fujifilm colour
  film in the direct layer (OFF/WEAK/STRONG, no trip into I.Q.),
  remembered per film within the current boot, OFF by default at
  every boot, mirrored in I.Q.
- 非富士档（RICOH 负/正、5207/5219/800T、Portra 400/Gold 200/
  Kodachrome 64）与黑白/SEPIA 无二级入口，FX 蓝不叠加。
  Non-Fujifilm films and monochrome/SEPIA get no secondary entry
  and FX Blue never stacks on them.
- COLOR CHROME EFFECT（色彩效果）只在 I.Q. 里（颗粒与 FX 蓝
  之间），关/弱/强全局默认关，可与 FX 蓝叠加；不进二级菜单。
  COLOR CHROME EFFECT lives in I.Q. only, never in the secondary.
- CLASSIC CHROME / PRO Neg. Hi 的 FX 强度减半（不绕过），
  NOSTALGIC Neg. 略强；其余富士彩色档弱 1× / 强 2×。均为自校准
  矩阵近似，不是富士原厂参数。
- 约 2 秒进系统（小 loader + RAM 差分热补丁，不是 30 秒全量镜像）。
  ~2 s boot via a small loader + RAM differential patching.

### 29 档顺序 / Film order

PROVIA → Velvia → ASTIA → CLASSIC CHROME → ETERNA → CLASSIC Neg. →
ETERNA BLEACH BYPASS → NOSTALGIC Neg. → REALA ACE → FORTE CHROME →
RICOH NEGATIVE → RICOH POSITIVE → Kodak Vision3 5207 →
Kodak Vision3 5219 → CineStill 800T → KODAK PORTRA 400 →
KODAK GOLD 200 → KODAK KODACHROME 64 → PRO Neg. Hi → PRO Neg. Std →
MONOCHROME 组 → ACROS 组 → SEPIA

## 构建 / Build

仓库里没有任何富士文件。你需要在本地提供三个公开可得的原厂输入，
构建器会逐一校验 SHA-256，不对就拒绝构建：

This repo contains no Fujifilm files. Supply three publicly
available stock inputs locally; the builder verifies each SHA-256
and refuses to build on any mismatch:

| 文件 File | 来源 Source | SHA-256 |
|---|---|---|
| `input/ffboot.bin` (46,505,984 B) | Fujimod X-T2 4.41 recovery SD 包 / recovery zip | `fff0913c8c9a51870e2e6e0da4aa5408a77c3ed508ea1c6157de0baa890006a2` |
| `input/ffsys.bin` (2,048 B) | 同上 / same zip | `b1e52216d083b43b430b2abcb880ebf72ca055c0ff9623d23bc03bddcb539351` |
| `input/FWUP0010.DAT` (53,543,964 B) | 富士官网 X-T2 固件 4.41 / official Fujifilm firmware 4.41 | `dd02ec5a862cf0e6f03a519a600ed99435efa442848249945b13ca6d78fabb25` |

图标与名称不在仓库里存原厂资产：新增档罐体图标是自绘字形
（`src/icons.py`），构建时从你提供的原厂镜像里提取 CLASSIC
CHROME 图标的 GVFF 模板（头/paint/路径头）再生成；名称/简介是
文本源码（`src/messages.py`）构建时编码；菜单表里的原厂行同样
构建时从原厂镜像提取（`src/surfaces.py`）。三个输入只用于本地
构建，**不要把任何 DAT 当固件刷入机身，更不要刷其他机型的
固件**。

No stock artwork is stored in this repo: added-film canister icons
are self-drawn glyphs (`src/icons.py`) rendered at build time onto
GVFF templates extracted from the stock CLASSIC CHROME icons in
your stock image; names/intros are text source (`src/messages.py`)
encoded at build time; stock menu rows are likewise extracted at
build time (`src/surfaces.py`). The three inputs are for local
building only -- **never flash any DAT into the camera, and never
flash another model's firmware**.

依赖：Python 3.10+、`clang`、`ld.lld`（汇编低 RAM 执行器）。

```sh
mkdir input   # 把上表三个文件放进来 / put the three files here
python3 build.py
# 输出 out/ffboot.bin (200,704 B) + out/ffsys.bin (2,048 B)
# ffboot.bin SHA-256 应为 / must be:
# f516bc2d783357c23d0d596ae63bb5ac8737612e7f1a3ae284e7dd5297f80c07
```

构建是确定性的并带自检：输入哈希、每个补丁的原厂字节、重建的
29 档目标镜像哈希、最终 ffboot 哈希，以及执行器在全部段加载
顺序下的离线模拟，全部通过才写出文件。

The build is deterministic and self-auditing: input hashes, every
patch's stock bytes, the reconstructed target hash, the final
ffboot hash, and an offline executor simulation in all segment-load
orders must pass before anything is written.

## 上机 / On camera

1. FAT32 卡，根目录**只放** `ffboot.bin` + `ffsys.bin` 两个文件
   （不要放 zip、README、DAT），插**卡槽 1**。
   FAT32 card, root contains **exactly** `ffboot.bin` +
   `ffsys.bin`, in **slot 1**.
2. 先切 PROVIA、自动关机设为关。关机状态按住**前拨轮按下 +
   Fn1** 开机，绿灯闪后松手，约 2 秒进 29 档系统。
   Set PROVIA first, auto power-off OFF. Hold **front command
   dial press + Fn1** while switching on, release after the green
   flash; ~2 s into the 29-film system.
   （Fujimod 目录里 X-T2 的后拨轮组合键条目对本机是错的，以上
   组合为真机验证。秒进原厂 15 档 = 组合键没触发，不是故障。）
3. 新档不要存进 C1–C7。结束时切回 PROVIA，关机再拔卡。
   Do not save new films into C1–C7. Switch back to PROVIA before
   powering off and removing the card.
4. 睡眠/关机后回原厂是正常现象，重新按组合键开机即可。
   Sleep/power-off returning to stock is expected, not a bug.

## 已知缺陷 / Known defect

**卡槽 2 存照片有缺陷：只用卡槽 1 存照片。** fastboot 线把
cache 同步入口 `0xcf20d0` 禁用（`bx lr`），大照片缓冲失去
D-cache 维护，卡 2 写入极慢、回看读下一张可能失败；原厂启动
读卡 2 正常。卡 2 里在 fastboot 下写的文件，在原厂读回确认前
都按有风险处理。

**Card slot 2 photo storage is defective: store photos on slot 1
only.** The cache-sync entry `0xcf20d0` is disabled (`bx lr`) in
this fastboot line, so large photo buffers lose D-cache maintenance:
slot-2 writes are very slow and playback of the next frame can fail.
Stock boot reads slot 2 normally.

## 硬件验证状态 / Hardware status

- v34（FX 二级 + 色彩效果 I.Q.）真机批准（2026-12-18）。
  v34 hardware-approved 2026-12-18.
- 本仓库构建的 v35 只改胶片顺序（Kodak 三档前移），其余与 v34
  逐字相同；v35 顺序版未单独回报真机结果，构建产物与交付的
  v35 包逐字节一致（SHA 见上）。
  v35 changes film order only, byte-identical to the delivered v35
  package; its hardware result was not separately reported.
- FX 二级形态 v26 起真机好评。EXIF/PTP/C 槽保存未完全验证。
  EXIF/PTP/custom-slot saving are not fully verified.

## 免责与许可 / Disclaimer & licence

非官方社区项目，与 FUJIFILM Corporation、Fujimod 无任何关联；
胶片名与商标归各自权利方。使用风险自负：可能启动失败、死机
（拔电池+拔卡回原厂）或数据丢失，先备份照片与设置，用独立
测试卡。不要把构建产物当机身固件升级文件刷入。

Unofficial community project, not affiliated with FUJIFILM
Corporation or Fujimod; film names and trademarks belong to their
owners. Use at your own risk: boot failure, freezes (remove battery
+ card to return to stock) or data loss are possible. Back up first,
use a spare test card, and never flash the output as a firmware
update.

本仓库自有代码与数据以 **GPL-3.0** 发布（见 `LICENSE`），衍生
作品必须同样开源。许可证只覆盖本仓库自有代码/数据，**不覆盖**
富士原厂固件、Fujimod 文件及任何商标；构建输入需自行合法取得。

This repository's own code and data are licensed under **GPL-3.0**
(see `LICENSE`); derivatives must remain open source. The licence
covers only this repo's own code/data -- **not** Fujifilm stock
firmware, Fujimod files, or any trademarks. Obtain build inputs
lawfully yourself.
