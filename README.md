<p align="center">
  <img src="assets/banner-crimson.png" alt="Crimson moon rising over a neon Neo-Tokyo pixel-art skyline" width="100%">
</p>

<h1 align="center">⚡ A J M Fairooz Rubayet</h1>

<p align="center">
  <b>Software &amp; Embedded Systems Engineer</b><br>
  bare-metal firmware · tiny operating systems · signal processing
</p>

<p align="center">
  <a href="https://github.com/jayemabu-spec/PillOS"><img src="https://img.shields.io/badge/Featured-PillOS-2DD4BF?style=for-the-badge" alt="Featured project: PillOS"></a>
  <a href="https://github.com/jayemabu-spec/CircuitLab-Edu"><img src="https://img.shields.io/badge/🚀_Featured-CircuitLab--Edu-00E5FF?style=for-the-badge" alt="Featured project: CircuitLab-Edu"></a>
</p>

<img align="right" width="168" alt="Cyberpunk pixel-art avatar" src="assets/avatar.png">

## 🖥️ `$ whoami`

```bash
$ whoami
fairooz · software & embedded systems engineer · CE student

$ cat focus.txt
- Embedded firmware & OS: bare-metal C kernels, drivers, bootloaders (PillOS)
- Microcontrollers: STM32 · RP2040 · SAMD21 · nRF52 · AVR
- Signals & sensing: IMU processing, fall detection, step counting
- Coding theory: Reed–Solomon, Viterbi decoding, compression

$ ./PillOS --boot
tiny preemptive OS · 6 microcontroller ports · no vendor SDKs
```

<br clear="right">

## 🛠️ Tech stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/C-A8B9CC?style=for-the-badge&logo=c&logoColor=black" alt="C">
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/Three.js-000000?style=for-the-badge&logo=threedotjs&logoColor=white" alt="Three.js">
</p>
<p>
  <img src="https://img.shields.io/badge/STM32-0B5FA5?style=for-the-badge&logo=stmicroelectronics&logoColor=white" alt="STM32">
  <img src="https://img.shields.io/badge/ESP32-E7352D?style=for-the-badge&logo=espressif&logoColor=white" alt="ESP32">
  <img src="https://img.shields.io/badge/KiCad-184B7B?style=for-the-badge&logo=kicad&logoColor=white" alt="KiCad">
  <img src="https://img.shields.io/badge/FPGA-Quartus%20Prime-6B21A8?style=for-the-badge" alt="FPGA / Quartus Prime">
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git">
  <img src="https://img.shields.io/badge/Raspberry_Pi_Pico-A22846?style=for-the-badge&logo=raspberrypi&logoColor=white" alt="Raspberry Pi Pico / RP2040">
  <img src="https://img.shields.io/badge/nRF52-00A9CE?style=for-the-badge" alt="nRF52">
</p>

## 🚀 Featured work

### 🐧 Featured project · [PillOS](https://github.com/jayemabu-spec/PillOS)

A tiny **preemptive operating system** for microcontrollers — round-robin kernel
(SysTick + `PendSV` on Cortex-M, naked-ISR switch on AVR), interactive UART shell,
heartbeat LED and OLED dashboard. Designed once, ported to **six chip families
with zero vendor SDKs** — every port is compile-verified (`-Werror`), host-tested
where portable, and shipped with prebuilt release binaries.

| Port | Chip | Flashing |
|---|---|---|
| [PillOS](https://github.com/jayemabu-spec/PillOS) | STM32F103 · Blue Pill | DFU / ST-Link |
| [PillOS-STM32F4-Discovery](https://github.com/jayemabu-spec/PillOS-STM32F4-Discovery) | STM32F407 @ 168 MHz | ST-Link |
| [PillOS-Pico-RP2040](https://github.com/jayemabu-spec/PillOS-Pico-RP2040) | RP2040 · Pico | drag-and-drop UF2 |
| [PillOS-SAMD21-Zero](https://github.com/jayemabu-spec/PillOS-SAMD21-Zero) | SAMD21G18A | SWD |
| [PillOS-nRF52840](https://github.com/jayemabu-spec/PillOS-nRF52840) | nRF52840 | SWD |
| [PillOS-ATmega328P-Uno](https://github.com/jayemabu-spec/PillOS-ATmega328P-Uno) | ATmega328P · Uno | ICSP |

`C11 · Cortex-M0+/M3/M4 · AVR · bare-metal · device drivers · UF2/boot2`

### 🚀 Featured short project · [CircuitLab-Edu](https://github.com/jayemabu-spec/CircuitLab-Edu)

A short project: an interactive 3D electronics laboratory · draggable 3D components, terminal-based wiring,
animated current flow, LED brightness, simulated NFC component identification, 12 guided
experiments, and RC/RL transient analysis. Circuit simulation via an MNA solver
(Kirchhoff's laws).

`TypeScript · React Three Fiber · Three.js · MNA solver · NFC hardware abstraction`

### 📡 Signals & sensing · Python

- **`falldetect`** · threshold-based fall detection from tri-axial accelerometer signals; two-stage impact + posture algorithm with an evaluation framework and synthetic-signal benchmarks
- **`imuorient`** · drift-resistant IMU orientation estimation: complementary and Mahony filters benchmarked against ground truth
- **`stepcount`** · adaptive step detection from accelerometer data: sliding-window threshold with gait generators and one-to-one matching evaluation

### 📶 Communications & coding theory

- **`reedesolomon`** · Reed–Solomon error correction over GF(256) with erasure support
- **`viterbidec`** · Viterbi trellis decoding for HMM sequence estimation and K=7 convolutional codes
- **`lzcompress`** · LZ77 + canonical Huffman compression codec (DEFLATE-style) with hash-chain matching

### 🧮 Algorithms & computer vision

- **`astargrid`** · A\* pathfinding on grids with heuristic search and path smoothing
- **`dbscan`** · DBSCAN density-based clustering accelerated with a balanced k-d tree
- **`houghlines`** · probabilistic Hough transform for line-segment detection
- **`myersdiff`** · Myers O(ND) line diff with linear-space refinement and unified-diff output

<sub>Every library above follows the same recipe: <code>src/</code> layout, a <code>tests/</code> suite, CI, and a README with the math kept honest. Source for the library projects is shared on request.</sub>

## 📊 GitHub stats

<p align="center">
  <img height="165" src="assets/stats.svg" alt="GitHub stats">
  <img height="165" src="assets/top-langs.svg" alt="Top languages">
</p>

<p align="center"><sub>Auto-updated daily by GitHub Actions · <a href="scripts/update_stats.py"><code>scripts/update_stats.py</code></a></sub>
</p>

## 🎯 Currently

- 🚀 Maintaining **PillOS** — six bare-metal OS ports (STM32 · RP2040 · SAMD21 · nRF52 · AVR)
- 🌐 Building interactive web/3D engineering tools (Three.js + TypeScript)
- 🔧 Writing small, tested Python libraries for DSP and embedded-adjacent problems
- 📟 Porting signal-processing ideas toward real STM32 / ESP32 hardware

## 📫 Connect

- 🌐 Portfolio: [jayemabu-spec.github.io](https://jayemabu-spec.github.io/)
- 💼 LinkedIn: [a-j-m-fairooz-rubayet](https://www.linkedin.com/in/a-j-m-fairooz-rubayet/)
- 📧 Email: ajmfairoozrubay@gmail.com

---

<p align="center">
  <img width="72" alt="Pixel avatar" src="assets/avatar.png"><br>
  <sub>Pixel avatar &amp; crimson-moon banner generated procedurally with Python + PIL · <a href="make_avatar.py"><code>make_avatar.py</code></a> · <a href="make_crimson_banner.py"><code>make_crimson_banner.py</code></a> · <i>"Hardware thinks in signals. Software makes them useful."</i></sub>
</p>
