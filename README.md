# A J M Fairooz Rubayet

Computer Engineering student at VILNIUS TECH (Vilnius, Lithuania), working on
embedded systems, firmware, operating systems, low-level programming, and
security tooling.

I build small, complete systems from first principles — bare-metal kernels
and board bring-up in C, offline protocol and security tools in Python/C++,
and KiCad PCB designs — with tests and honest documentation of what is
implemented, emulated, and still unverified.

**Technologies:** C, C++, Python, Java, TypeScript · ARM Cortex-M, AVR,
ESP32 · KiCad, SKiDL, FreeRouting · Linux, Git, GitHub Actions

## Selected projects

- **[PillOS](https://github.com/fairooz-rubayet/PillOS)** — tiny preemptive
  round-robin OS for microcontrollers (STM32F103/F407, RP2040, SAMD21,
  nRF52840, ATmega328P): bare-metal C11 kernel, per-MCU ports, host tests for
  scheduler logic, and a separate cooperative portable HAL.
- **[Dausos Observatory](https://github.com/fairooz-rubayet/dausos-observatory)**
  — independent research dashboard for the public Dausos VPN research
  protocol: Python analysis services, a Rust diagnostic tool, and a
  TypeScript frontend (type-checked and built in CI).
- **[NetScope](https://github.com/fairooz-rubayet/netscope-network-protocol-analyzer)**
  — offline PCAP protocol analyzer (Ethernet/VLAN/IPv4/IPv6/TCP/UDP/ICMP,
  DNS and HTTP dissection, filter language, JSON reports) with a
  dependency-free C++17 companion summariser.
- **[SealBox](https://github.com/fairooz-rubayet/sealbox-file-encryption)** —
  authenticated file encryption (PBKDF2-HMAC-SHA256 + AES-256-GCM from the
  `cryptography` library) with a versioned header bound as GCM associated
  data, so any header or ciphertext tampering fails authentication.
- **[Reed-Solomon](https://github.com/fairooz-rubayet/reedesolomon)** —
  Reed-Solomon error correction over GF(256) with erasure support,
  implemented from scratch and covered by decoder/correction tests.
- **[Agro Tank Controller PCB](https://github.com/fairooz-rubayet/Agro-tank-controller-PCB)**
  — KiCad design for an ESP32-C3 + DRV8833 agricultural tank/pump
  controller: schematic ERC-clean, routed 2-layer board, DRC 0 errors
  (verified with KiCad CLI), fabrication package included.

## Elsewhere

- Portfolio: https://fairooz-rubayet.github.io/
- PillOS documentation site: https://fairooz-rubayet.github.io/PillOS/

The remaining repositories contain a larger body of focused work in the same
areas — algorithms implemented from scratch, educational OS kernels,
security utilities, signal processing, and small tested CLI tools in Python
and Java.
