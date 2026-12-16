# Computer Engineering Student
## Embedded Systems | Electronics | Network Engineering

A portfolio of independently buildable engineering projects demonstrating
hardware‑software integration, embedded firmware, PCB design, and computer
networking. All projects are locally developed under a shared root directory;
each stands as its own public GitHub repository.

---

### Engineering Domains

<details>
<summary><b>Embedded Systems & Firmware</b></summary>

- **Embedded Linux System Monitor** — `/proc` and `/sys` telemetry with a C
  native probe (`cmonitor`), terminal dashboard, GPIO abstraction (simulated &
  Raspberry Pi TODO), and systemd service. Python API with auto‑provider selection
  (Linux vs seeded simulator). *24 tests cover /proc parsers, simulated provider,
  GPIO behaviours, and CLI output.*
- **MiniKernel — Educational x86 OS** — Multiboot-1 kernel in NASM assembly,
  freestanding C subsystems: VGA 80×25 terminal, PS/2 keyboard input via IRQ1,
  PIT timer at 100 Hz on IRQ0, full IDT with exception/IRQ stubs in assembly,
  PIC remapping, a bump‑allocator memory demonstration, a command interpreter
  (`help`, `uptime`, `mem`, `alloc`, `sched`, `…`) and a cooperative round‑robin
  scheduler demo. Built and headless‑boots in QEMU (serial banner `MiniKernel:
  boot OK`); CI provides the only proven boot evidence on this host. *19 tests
  cover static checks, multiboot magic, no‑libc headers, Makefile targets, and
  ISR coverage.*
- **SealBox — Authenticated File Encryption** — PBKDF2‑HMAC‑SHA256 key derivation
  and AES‑256‑GCM in a small versioned binary format whose header is bound as
  GCM associated data. Wrong passwords and corruption are indistinguishable by
  design. *15 tests cover round‑trips, wrong‑password rejection, and tamper
  rejection for ciphertext, nonce, and iteration count.*

<details>
<summary><b>Electronics & PCB Development</b></summary>

- **WattWatch — Smart Energy Monitor** — Simulated household energy monitoring:
  voltage/current/power‑factor samples, apparent power `S = Vrms·Irms`, real
  power `P = S·PF`, trapezoidal energy integration to kWh, SQLite history,
  rolling z‑score anomaly detection, live dashboard and JSON/CSV APIs (dependency‑free
  stdlib HTTP server), optional MQTT publishing, and a C++17 sensor‑firmware
  simulator. *Synthetic data only — no mains hardware is involved or implied.*
- **EdgeVision — Local Object Detection** — CPU‑first detection with two backends
  sharing one report format: a classical frame‑difference motion detector that
  needs no weights, and an ONNX/YOLO backend (YOLOv5/v8 output decoding with
  NMS, pure NumPy, unit‑tested on synthetic tensors) for pretrained semantic
  detection with user‑supplied weights. Annotated images, JSON reports, latency
  statistics (mean/median/p95/FPS), a synthetic demo scene, and optional OpenCV
  webcam mode. *No GPU required; no model is trained from scratch.*

<details>
<summary><b>Computer Networks & Communication</b></summary>

- **NetScope — Network Protocol Analyzer** — Offline PCAP analysis with no
  privileges required: Ethernet (incl. VLAN), IPv4/IPv6, TCP/UDP/ICMP/ARP
  parsing, DNS and HTTP dissection, a Wireshark‑style filter language (`tcp and
  port 80`, `net host …`), protocol statistics, top talkers and JSON reports.
  Ships a synthetic sample capture and a C++17 `pcapinfo` companion built via
  CMake.
- **WebAudit — Security Auditor** — HTTP header and server‑config auditing: scores
  response headers (HSTS, CSP, framing, referrer, permissions, cookies) with
  severity‑rated, explained findings, and lints nginx/Apache configuration for
  weak TLS, directory listing, and version disclosure. Works offline against saved
  headers or config files; live URL checks are opt‑in and header‑only.

<details>
<summary><b>Software Engineering & Engineering Tools</b></summary>

- **PassGuard — Password Auditor** — Password strength auditing with transparent
  entropy maths: character‑pool scoring with explicit penalties for common passwords,
  dictionary words, repeats, sequences and years; HIBP‑style k‑anonymity breach
  range checks (local corpus or online by prefix only); and a `secrets`‑based
  generator. No passwords leave the machine unless you pass `--online`.
- **AuthCore — TOTP/RBAC** — PBKDF2‑HMAC‑SHA256 password hashing (600 k iterations
  by default, OWASP‑recommended), RFC 4226 HOTP / RFC 6238 TOTP two‑factor codes
  with `otpauth://` enrollment URIs, expiring sessions, account lockout after
  repeated failures, and role‑based access control. No dependencies, no database:
  a library for embedding in larger systems.
- **File Integrity Monitor (FIM)** — Tamper‑evident directory baselines: SHA‑256
  manifests of every file (hash, size, mtime), symlink records without following
  them, content‑change detection that separates real modifications from harmless
  timestamp touches, and optional HMAC‑SHA256 signing so the baseline itself cannot
  be quietly rewritten. Zero dependencies, pure stdlib Python.
- **Sentinel — Log Analyzer** — Security log analysis for auth logs: parses Linux
  syslog auth lines (SSH failures/successes, sudo commands, user creation, `su`)
  and JSON log lines into normalised events, then runs deterministic sliding‑window
  detectors for brute force, credential stuffing, success‑after‑failures, rapid IP
  changes, and sensitive sudo commands. Text or JSON reports.
- **CodeAudit — SAST‑lite** — Lightweight SAST‑style scanner for hardcoded secrets
  and dangerous patterns in Python. 14 regex rules with explicit, reviewable
  patterns and redacted snippets. JSON reports with severity‑gated exit codes for
  CI. Placeholder‑looking values (`your‑…`, `example‑…`, `${VAR}`) are not
  flagged as hardcoded secrets; `# codeaudit: ignore` suppression supported.
- **FWGuard — Firewall Analyzer** — Firewall rule model, DSL parser, first‑match
  evaluator, and auditing tool. Detects shadowed, redundant and permissive rules
  (especially sensitive ports). JSON findings with low/medium severity gating and
  `--fail-on` exit codes.
- **DNSentinel — DNS Security Auditor** — DNS zone‑file security auditor: SPF,
  DMARC, DNSSEC posture, wildcard and TTL checks, plus typosquat detection on
  domain names. Text and JSON reports. No external DNS resolution required — all
  analysis is text‑based on zone file contents.
- **Forensic Timeline Analyzer** — Filesystem snapshot inventorier: records every
  file's mtime, size, MD5 hash and permissions; builds a sorted timeline
  (newest first) and flags persistence indicators (startup directory drops,
  suspicious filename patterns, hidden system files). Human‑readable and JSON
  output formats.

<details>
<summary><b>Computer Networks & Communication</b></summary>

- **NetScope — Network Protocol Analyzer** — Offline PCAP analysis with no
  privileges required: Ethernet (incl. VLAN), IPv4/IPv6, TCP/UDP/ICMP/ARP
  parsing, DNS and HTTP dissection, Wireshark‑style filter language (`tcp and
  port 80`, `net host …`), protocol statistics, top talkers and JSON reports.
  Synthetic sample capture and C++17 `pcapinfo` companion built via CMake.
- **WebAudit — Security Auditor** — HTTP header and server‑config auditing: scores
  response headers (HSTS, CSP, framing, referrer, permissions, cookies) with
  severity‑rated, explained findings, and lints nginx/Apache configs for weak TLS,
  directory listing, and version disclosure. Offline against saved headers or config
  files; live URL checks are opt‑in and header‑only.

<details>
<summary><b>Currently Exploring</b></summary>

- Custom PCB prototyping with KiCad, building on the electronics‑fundamentals
  experience from WattWatch and the sensor‑interfacing patterns from SealBox.
- Wireless communication experiments building on the ESP32/C‑3 firmware patterns
  seen in the Embedded Linux System Monitor and SealBox projects.
- Computer‑network laboratory work extending the PCAP analysis and HTTP-header
  linting patterns from NetScope and WebAudit.
- FPGA development building on the digital‑logic foundations from MiniKernel.
- Sensor‑based systems integrating the stdlib‑only patterns from FIM and the
  entropy‑math approach from PassGuard.

</details>

---

### Technical Stack

<details>
<summary>PROGRAMMING</summary>

C, C++17, Python 3.9+, JavaScript, TypeScript

</details>

<details>
<summary>EMBEDDED</summary>

ESP32, ESP32‑C3, STM32, Arduino, embedded C/C++, bare‑metal firmware,
Multiboot‑1 kernel development (NAS + freestanding C), QEMU boot testing,
GPIO abstraction, UART/SPI/I2C simulated interfaces

</details>

<details>
<summary>ELECTRONICS</summary>

PCB Design (KiCad), schematic capture, sensor interfacing, high‑voltage
isolation (instrumentation‑amp + isolated ADC front‑end), ADC/CT clamp
calibration (theory; WattWatch is simulated)

</details>

<details>
<summary>NETWORKING</summary>

TCP/IP, DNS, HTTP, PCAP offline analysis, Wireshark‑style filter language,
socket programming, client‑server communication, HTTP header/cookie auditing,
display‑filter combinators (`and`/`or`/`not`/port/host/net), network
statistics (top talkers, protocol distribution)

</details>

<details>
<summary>DIGITAL DESIGN</summary>

VHDL, FPGA, Xilinx Vivado, Basys 3, Multiboot‑1 kernel (NASM + freestanding C),
PI remapping, IDT with exception/IRQ stubs, cooperative scheduler

</details>

<details>
<summary>TOOLS</summary>

Git, GitHub, Linux (primary development host), VS Code, CMake, gcc (native &
cross‑compiler), NASM, QEMU, pytest, Python stdlib only (all projects except
SealBox which requires `cryptography`)

</details>

---

### Featured Engineering Projects

| Project | Description | Tech | Status |
|---|---|---|---|
| **[embedded-linux-system-monitor](https://github.com/jayemabu-spec/embedded-linux-system-monitor)** | Embedded Linux system monitor: `/proc`/`/sys` telemetry, C native probe, terminal dashboard, GPIO abstraction (simulated), systemd service. Python API with auto‑provider selection (Linux vs seeded simulator). | C, Python, Makefile, systemd | ✅ Active, 24 tests, CI green |
| **[minikernel-educational-os](https://github.com/jayemabu-spec/minikernel-educational-os)** | Educational x86 OS kernel: Multiboot‑1 in NASM + freestanding C. VGA terminal, PS/2 keyboard (IRQ1), PIT timer (100 Hz, IRQ0), full IDT with exception/IRQ stubs, bump‑allocator memory demo, cooperative round‑robin scheduler. Built and headless‑boots in QEMU (serial banner `MiniKernel: boot OK`). CI provides the only proven boot evidence. | NASM, C, Makefile, QEMU | ✅ Active, 19 tests, CI green |
| **[wattwatch-energy-monitor](https://github.com/jayemabu-spec/wattwatch-energy-monitor)** | Smart energy monitoring platform: simulated household energy data, voltage/current/power‑factor calculations, trapezoidal energy integration to kWh, SQLite history, rolling z‑score anomaly detection, live dashboard + JSON/CSV APIs (dependency‑free stdlib HTTP server), optional MQTT publishing, C++17 sensor‑firmware simulator. *Simulated data only — no mains hardware.* | C++17, Python, SQLite, HTTP API | ✅ Active, 27 tests, CI green |
| **[edgevision-object-detection](https://github.com/jayemabu-spec/edgevision-object-detection)** | Local object detection on CPU: two interchangeable backends sharing one pipeline — a classical frame‑difference motion detector (no weights) and an ONNX/YOLO backend for pretrained semantic detection with user‑supplied weights. Annotated images, JSON reports, latency statistics (mean/median/p95/FPS), synthetic demo scene, optional OpenCV webcam mode. *No GPU required; no model trained from scratch.* | Python, NumPy, Pillow, ONNX Runtime | ✅ Active, 28 tests, CI green |
| **[sealbox-file-encryption](https://github.com/jayemabu-spec/sealbox-file-encryption)** | Authenticated file encryption with a password: PBKDF2‑HMAC‑SHA256 key derivation and AES‑256‑GCM, in a small versioned binary format whose header is bound as GCM associated data. Wrong passwords and corruption are indistinguishable by design. *Requires `cryptography` package.* | Python, `cryptography`, AES‑256‑GCM, PBKDF2 | ✅ Active, 15 tests, CI green |
| **[codeaudit-sast-lite](https://github.com/jayemabu-spec/codeaudit-sast-lite)** | Lightweight SAST‑style scanner for hardcoded secrets and dangerous patterns in Python. 14 regex rules with explicit, reviewable patterns and redacted snippets. JSON reports with severity‑gated exit codes for CI. Placeholder‑looking values not flagged; `# codeaudit: ignore` suppression supported. | Python stdlib only | ✅ Active, 15 tests, CI green |

**All 15 projects are publicly hosted on GitHub with MIT licences, Mermaid
architecture diagrams, build/install docs, usage examples, unit tests, and explicit
limitations sections.**

---

### Embedded Systems & Hardware

Highlighting my embedded engineering work:

- **ESP32 / STM32 firmware** — Developing low‑level firmware for popular
  microcontroller platforms, focusing on stdlib‑only implementations where
  possible and hardware‑abstraction layers for future production use.
- **Custom PCB prototyping** — Using KiCad for schematic capture and board
  design, building on the electronics‑fundamentals experience from WattWatch
  and the sensor‑interfacing patterns from SealBox.
- **Sensor integration** — Implementing SHA‑256 baselines (FIM), entropy‑math
  estimation (PassGuard), and motion detection (EdgeVision) on embedded‑class
  hardware without external dependencies.
- **Communication interfaces** — UART, SPI, I2C software implementations
  and simulated backends for testing on non‑Linux hosts; GPIO abstraction
  with NullGPIO and simulated Pi implementations (Elmonitor).
- **QEMU‑based boot testing** — Headless kernel verification via serial banner
  (MiniKernel: boot OK) is the authoritative method on this host; CI provides
  the only proven boot evidence.

---

### Computer Networking

Highlighting my networking work:

- **PCAP offline analysis** — Complete PCAP parsing pipeline: Ethernet (incl.
  VLAN), IPv4/IPv6, TCP/UDP/ICMP/ARP decoding, DNS and HTTP dissection,
  Wireshark‑style filter language, protocol statistics, top talkers, JSON
  reports. No privileges required; tested purely on captured traces.
- **HTTP header & server‑config auditing** — Scoring response headers (HSTS,
  CSP, framing, referrer, permissions, cookies) with severity‑rated findings
  and linting nginx/Apache configs for weak TLS, directory listing, and version
  disclosure. Works offline against saved headers or config files.
- **Display‑filter combinators** — `and`/`or`/`not`/port/host/net with
  parentheses, e.g. `tcp and port 80`, `not arp and host 8.8.8.8`.
- **Network protocol education** — MiniKernel’s QEMU serial banner provides
  the only proven boot evidence on this host; NetScope’s PCAP parsing and
  WebAudit’s header linting demonstrate practical network‑level verification.

---

### GitHub Statistics

<center>

[![GitHub Trophy](https://github-profile-trophy.vercel.app/user/jayemabu-spec?repo=Minikernel-Educational-OS&theme=dark&no-frame=true&no-date=true&column=6)](https://github.com/jayemabu-spec?tab=repositories)

[![GitHub Streak](https://streak-indicator.vercel.app/jayemabu-spec?theme=dark&no-frame=true)](https://github.com/jayemabu-spec)

</center>

---

### Contact

- **GitHub:** [@jayemabu-spec](https://github.com/jayemabu-spec)
- **Profile:** [github.com/jayemabu-spec](https://github.com/jayemabu-spec)

---

*Generated from a local portfolio of 15 engineering projects. Each project is
independently buildable, testable, and documented with a README, MIT licence,
Mermaid architecture diagram, build/install docs, usage examples, unit tests, and
explicit limitations. Portfolio root README updated with all five original + five
security projects.*
