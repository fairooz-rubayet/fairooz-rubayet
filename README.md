<div align="center">

<img src="assets/github-banner-sam.png" width="100%" alt="A J M Fairooz Rubayet - Computer Engineering cyberpunk banner" />

<sub><code>┌──────────────────────────────────────────────────────────────────────────┐</code></sub><br/>
<sub><code>│&nbsp; BOOT&nbsp;&gt;&nbsp; fairooz-rubayet&nbsp;│&nbsp; STATUS:&nbsp; BUILDING&nbsp;&nbsp;│&nbsp; MODE:&nbsp; ENGINEERING &amp; EXPERIMENTATION&nbsp; │</code></sub><br/>
<sub><code>│&nbsp; FOCUS&nbsp;&gt;&nbsp; embedded firmware · custom PCB design · networking · digital systems&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│</code></sub><br/>
<sub><code>└──────────────────────────────────────────────────────────────────────────┘</code></sub>

<br/>

[![Profile](https://img.shields.io/badge/GitHub-fairooz--rubayet-0d1f1f?style=flat-square&logo=github&logoColor=E63946&labelColor=0d0d0d)](https://github.com/fairooz-rubayet)
[![Portfolio](https://img.shields.io/badge/Portfolio-fairooz--rubayet.github.io-0d1f1f?style=flat-square&logo=googlechrome&logoColor=FF8C8C&labelColor=0d0d0d)](https://fairooz-rubayet.github.io/)
[![PillOS](https://img.shields.io/badge/PillOS-repo-0d0d0d?style=flat-square&logo=github&logoColor=E63946&labelColor=0d0d0d)](https://github.com/fairooz-rubayet/PillOS)
[![Focus](https://img.shields.io/badge/focus-embedded_%7C_electronics_%7C_networking-0d1f1f?style=flat-square&labelColor=0d0d0d&color=2a0f0f)](https://github.com/fairooz-rubayet)

</div>

---

## `> whoami`

Computer Engineering student at VILNIUS TECH (Vilnius, Lithuania), working on embedded systems, firmware, operating systems, low-level programming, and security tooling.

I build small, complete systems from first principles — bare-metal kernels and board bring-up in C, offline protocol and security tools in Python/C++, and KiCad PCB designs — with tests and honest documentation of what is implemented, emulated, and still unverified.

```text
identity  : A J M Fairooz Rubayet (fairooz-rubayet)
discipline: Computer Engineering
workspace : embedded systems · custom PCB design · networking · digital systems · algorithms
approach  : implement it -> test it -> document the limits honestly
```

---

## `> system --focus`

<table>
<tr>
<td width="50%" valign="top">

**`[01] Embedded Systems & Firmware`**  
Bare-metal C/ASM on STM32, RP2040, SAMD21, nRF52840, AVR and ESP32. Preemptive kernels, UART shells, board bring-up, and Linux-side telemetry from `/proc`/`/sys`.

</td>
<td width="50%" valign="top">

**`[02] Electronics & PCB Design`**  
Custom PCB design in KiCad (schematic to layout to assembled hardware), SKiDL design flows, circuit simulation, and power/electronics projects.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**`[03] Networking & Digital Systems`**  
Offline PCAP protocol analysis, TCP/UDP/DNS/HTTP parsing, packet filtering, and an educational x86 kernel with interrupts, PIT timer, keyboard IRQ, and a shell.

</td>
<td width="50%" valign="top">

**`[04] Algorithms & Signal Processing`**  
Implementations of coding-theory, compression, clustering, pathfinding, diff, and vision primitives, built to understand the mechanics, not just call a library.

</td>
</tr>
</table>

---

## `> monitor --stats`

<div align="center">
  <img height="165" src="https://github-readme-stats-sigma-five.vercel.app/api?username=fairooz-rubayet&show_icons=true&hide_border=true&bg_color=0d1117&title_color=E63946&icon_color=D4A574&text_color=c9d1d9&ring_color=E63946&cache_seconds=3600&v=20261223" alt="GitHub stats for fairooz-rubayet" />
  <img height="165" src="https://github-readme-stats-sigma-five.vercel.app/api/top-langs/?username=fairooz-rubayet&layout=compact&hide_border=true&bg_color=0d1117&title_color=E63946&text_color=c9d1d9&langs_count=8&cache_seconds=3600&v=20261223" alt="Top languages for fairooz-rubayet" />
</div>

<div align="center">
  <img height="165" src="https://streak-stats.demolab.com?user=fairooz-rubayet&hide_border=true&background=0D1117&ring=E63946&fire=FF8C8C&currStreakLabel=E63946&sideLabels=C9D1D9&dates=8B949E&currStreakNum=C9D1D9&sideNums=C9D1D9&v=20261223" alt="GitHub contribution streak for fairooz-rubayet" />
</div>

<sub>Dynamic cards are provided by third-party GitHub-readme services; see repositories for source-of-truth project details.</sub>

---

## `> ls ./featured --detail`

Selected for engineering depth and breadth (not an exhaustive list). Each entry links to the public repository.

<table>
<tr>
<td width="50%" valign="top">

### [PillOS](https://github.com/fairooz-rubayet/PillOS)
`C` `bare-metal` `Cortex-M` `AVR` `RTOS`

Tiny preemptive round-robin OS for microcontrollers (STM32F103/F407, RP2040, SAMD21, nRF52840, ATmega328P): bare-metal C11 kernel, per-MCU ports, host tests for scheduler logic, and a separate cooperative portable HAL.

`status: public` · `tests: yes` · `docs: yes`

</td>
<td width="50%" valign="top">

### [Dausos Observatory](https://github.com/fairooz-rubayet/dausos-observatory)
`Python` `Rust` `TypeScript` `CI`

Independent research dashboard for the public Dausos VPN research protocol: Python analysis services, a Rust diagnostic tool, and a TypeScript frontend (type-checked and built in CI).

`status: public` · `tests: yes` · `CI: yes`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [NetScope](https://github.com/fairooz-rubayet/netscope-network-protocol-analyzer)
`Python` `C++17` `PCAP`

Offline PCAP protocol analyzer (Ethernet/VLAN/IPv4/IPv6/TCP/UDP/ICMP, DNS and HTTP dissection, filter language, JSON reports) with a dependency-free C++17 companion summariser.

`status: public` · `tests: yes` · `CI: yes`

</td>
<td width="50%" valign="top">

### [SealBox](https://github.com/fairooz-rubayet/sealbox-file-encryption)
`Python` `cryptography` `AES-256-GCM`

Authenticated file encryption (PBKDF2-HMAC-SHA256 + AES-256-GCM from the `cryptography` library) with a versioned header bound as GCM associated data, so any header or ciphertext tampering fails authentication.

`status: public` · `tests: yes`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Reed-Solomon](https://github.com/fairooz-rubayet/reedesolomon)
`Python` `coding theory` `GF(256)`

Reed-Solomon error correction over GF(256) with erasure support, implemented from scratch and covered by decoder/correction tests.

`status: public` · `tests: yes`

</td>
<td width="50%" valign="top">

### [Agro Tank Controller PCB](https://github.com/fairooz-rubayet/Agro-tank-controller-PCB)
`KiCad` `ESP32-C3` `DRV8833`

KiCad design for an ESP32-C3 + DRV8833 agricultural tank/pump controller: schematic ERC-clean, routed 2-layer board, DRC 0 errors (verified with KiCad CLI), fabrication package included.

`status: public` · `ERC/DRC verified`

</td>
</tr>
</table>

<details>
<summary><b><code>[+] more public work (embedded / networking / algorithms / tools)</code></b></summary>
<br/>

The remaining public repositories contain a larger body of focused work in the same areas — algorithms implemented from scratch, educational OS kernels, security utilities, signal processing, and small tested CLI tools in Python and Java.

- Network/security collection: [network-projects](https://github.com/fairooz-rubayet/network-projects)
- Algorithms/tools collection: [algorithms-from-scratch](https://github.com/fairooz-rubayet/algorithms-from-scratch) · [student-projects](https://github.com/fairooz-rubayet/student-projects)
- Portfolio: [fairooz-rubayet.github.io](https://fairooz-rubayet.github.io/)
- PillOS docs: [fairooz-rubayet.github.io/PillOS](https://fairooz-rubayet.github.io/PillOS/)

</details>

---

## `> cat /proc/stack`

> Only technologies evidenced by public repositories or documented work.

<div align="center">

| `DOMAIN` | `TOOLS / TECHNOLOGIES` |
|:---|:---|
| **Languages** | ![C](https://img.shields.io/badge/C-0d1f1f?style=flat-square&logo=c&logoColor=E63946) ![Python](https://img.shields.io/badge/Python-0d1f1f?style=flat-square&logo=python&logoColor=E63946) ![TypeScript](https://img.shields.io/badge/TypeScript-0d1f1f?style=flat-square&logo=typescript&logoColor=E63946) ![C++](https://img.shields.io/badge/C%2B%2B-0d1f1f?style=flat-square&logo=cplusplus&logoColor=E63946) ![JavaScript](https://img.shields.io/badge/JavaScript-0d1f1f?style=flat-square&logo=javascript&logoColor=FF8C8C) ![Assembly](https://img.shields.io/badge/Assembly-0d1f1f?style=flat-square&logo=assemblyscript&logoColor=FF8C8C) |
| **Embedded** | ![STM32](https://img.shields.io/badge/STM32-0d1f1f?style=flat-square&logo=stmicroelectronics&logoColor=E63946) ![RP2040](https://img.shields.io/badge/RP2040-0d1f1f?style=flat-square&logo=raspberrypi&logoColor=E63946) ![ESP32](https://img.shields.io/badge/ESP32-0d1f1f?style=flat-square&logo=espressif&logoColor=E63946) ![nRF52](https://img.shields.io/badge/nRF52840-0d1f1f?style=flat-square&logo=nordicsemiconductor&logoColor=E63946) ![AVR](https://img.shields.io/badge/AVR%20%2F%20SAMD21-0d1f1f?style=flat-square&logo=arduino&logoColor=E63946) ![Bare Metal](https://img.shields.io/badge/Bare--Metal-0d1f1f?style=flat-square&logoColor=FF8C8C) |
| **Electronics / PCB** | ![KiCad](https://img.shields.io/badge/KiCad-0d1f1f?style=flat-square&logo=kicad&logoColor=E63946) ![SKiDL](https://img.shields.io/badge/SKiDL-0d1f1f?style=flat-square&logo=python&logoColor=FF8C8C) ![FreeRouting](https://img.shields.io/badge/FreeRouting-0d1f1f?style=flat-square&logoColor=FF8C8C) |
| **Networking** | ![PCAP](https://img.shields.io/badge/PCAP-0d1f1f?style=flat-square&logo=wireshark&logoColor=E63946) ![TCP/IP](https://img.shields.io/badge/TCP%2FIP-0d1f1f?style=flat-square&logoColor=E63946) ![DNS/HTTP](https://img.shields.io/badge/DNS%20%2F%20HTTP-0d1f1f?style=flat-square&logoColor=FF8C8C) |
| **Algorithms** | ![Coding Theory](https://img.shields.io/badge/Coding%20Theory-0d1f1f?style=flat-square&logoColor=E63946) ![Compression](https://img.shields.io/badge/Compression-0d1f1f?style=flat-square&logoColor=E63946) ![Graph/Search](https://img.shields.io/badge/Graph%20%2F%20Search-0d1f1f?style=flat-square&logoColor=FF8C8C) |
| **Tools** | ![Git](https://img.shields.io/badge/Git-0d1f1f?style=flat-square&logo=git&logoColor=E63946) ![Linux](https://img.shields.io/badge/Linux-0d1f1f?style=flat-square&logo=linux&logoColor=E63946) ![QEMU](https://img.shields.io/badge/QEMU-0d1f1f?style=flat-square&logo=qemu&logoColor=E63946) ![CMake](https://img.shields.io/badge/CMake-0d1f1f?style=flat-square&logo=cmake&logoColor=E63946) ![GHA](https://img.shields.io/badge/GitHub%20Actions-0d1f1f?style=flat-square&logo=githubactions&logoColor=E63946) ![pytest](https://img.shields.io/badge/pytest-0d1f1f?style=flat-square&logo=pytest&logoColor=FF8C8C) |

</div>

---

## `> tail -f /var/log/exploring.log`

```text
[active]  deeper RTOS/kernel primitives on ARM Cortex-M
[active]  digital communications labs (modulation, FEC, channel models)
[active]  FPGA / digital logic design fundamentals
[active]  custom PCB design for real, testable embedded hardware
[queued]  signal processing on real sensor data (with measured ground truth)
```

---

## `> ping fairooz-rubayet`

<div align="center">

[![GitHub](https://img.shields.io/badge/github.com%2Ffairooz--rubayet-0d1f1f?style=for-the-badge&logo=github&logoColor=E63946)](https://github.com/fairooz-rubayet)
[![Portfolio](https://img.shields.io/badge/fairooz--rubayet.github.io-0d1f1f?style=for-the-badge&logo=googlechrome&logoColor=FF8C8C)](https://fairooz-rubayet.github.io/)

<sub><code>built with curiosity · tested where possible · limits documented</code></sub>

</div>

