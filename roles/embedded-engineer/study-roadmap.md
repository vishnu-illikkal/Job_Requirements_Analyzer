# Study Roadmap: Embedded Engineer

## Target Role & Market Snapshot
Based on **24** analyzed embedded, firmware, and systems software job postings in [market-overview.md](./analysis/market-overview.md), companies overwhelmingly hire for **strong `C` fundamentals (22/24, 92%)**, **`C++` (14/24, 58%)**, **board bring-up & hardware-software integration (14/24, 58%)**, and hands-on experience in either **RTOS (`FreeRTOS`/`Zephyr`, 12/24, 50%)** or **Embedded Linux (12/24, 50%)** on **`ARM` / `SoC` architectures (12/24, 50%)**.

This roadmap is tailored for a motivated undergraduate or entry-level learner aiming to pass technical screens and build a portfolio that directly matches what hiring teams test.

---

## Phase 1: Core Foundations (Tier 1 — Non-Negotiable)

### 1.1 Embedded `C` Mastery (Requested by 22/24 companies, 92%)
- **Topics**: Pointers, pointer arithmetic, function pointers, `volatile`, `const`, `static`, bitwise operations, `struct` padding/alignment, memory layout (`.text`, `.data`, `.bss`, stack, heap), and header/linker-script basics.
- **Done when you can**:
  - Write ring buffers, bit-manipulation macros, and state machines in `C` without dynamic `malloc()`/`free()`.
  - Explain why `volatile` is required for memory-mapped I/O registers and ISR-shared flags.

### 1.2 Computer Architecture & `ARM Cortex-M` Basics (Requested by 12/24 companies, 50%)
- **Topics**: Memory-mapped I/O, interrupt vector tables, NVIC, timers, SysTick, DMA basics, and bare-metal register-level programming (8/24 companies, 33%).
- **Done when you can**:
  - Blink an LED and trigger a timer interrupt on an `STM32` (or similar `ARM Cortex-M` MCU) using register-level `C` or minimal HAL.

---

## Phase 2: Practical Stack & Tooling (Tier 1 + Tier 2)

### 2.1 Serial Buses & Device Drivers (Drivers: 12/24, 50%; `I2C`/`SPI`/`UART`: 10/24, 42%)
- **Topics**: `UART` (baud rate, framing, DMA), `SPI` (CPOL/CPHA, chip select), `I2C` (start/stop, ACK/NACK, pull-ups, clock stretching). Writing clean, layered peripheral drivers.
- **Done when you can**:
  - Interface an external sensor (e.g., IMU or temperature sensor) over `I2C` or `SPI` and stream formatted telemetry over `UART` without blocking `delay()` loops.

### 2.2 Real-Time Operating Systems — `FreeRTOS` / `Zephyr` (Requested by 12/24 companies, 50%)
- **Topics**: Tasks/threads, preemptive scheduling, priorities, mutexes vs. binary/counting semaphores, queues, software timers, priority inversion, and ISR-to-task synchronization (`xQueueSendFromISR`).
- **Done when you can**:
  - Architect a multi-task firmware application (e.g., sensor acquisition task + comms task + CLI task) with zero race conditions or deadlocks.

### 2.3 `C++` for Embedded & `Embedded Linux` Basics (`C++`: 14/24, 58%; `Embedded Linux`: 12/24, 50%)
- **Topics**:
  - `C++`: RAII, classes/interfaces without RTTI/exceptions, `constexpr`, templates for zero-overhead drivers.
  - `Embedded Linux`: Cross-compilation, `Linux` user-space systems programming (sockets, POSIX threads, `sysfs`/`ioctl`), `Device Tree` basics, and kernel module/driver concepts.
- **Done when you can**:
  - Cross-compile a `C++` or `C` daemon for an `ARM` Linux board (e.g., Raspberry Pi / BeagleBone / QEMU) that reads hardware/socket data and logs it cleanly.

### 2.4 Hardware Debugging & `Git` (Debugging: 9/24, 38%; `Git`: 7/24, 29%)
- **Topics**: `JTAG`/`SWD` step debugging (`GDB` / `OpenOCD`), reading `I2C`/`SPI`/`UART` waveforms with a logic analyzer, and `Git` branching/PR workflows.
- **Done when you can**:
  - Capture and decode a failing `I2C` or `SPI` transaction on a logic analyzer and fix the timing/configuration bug.

---

## Phase 3: Portfolio Projects (Prove It)

Build **2–3** well-documented projects on GitHub (with schematics, block diagrams, and logic-analyzer/oscilloscope captures):

1. **RTOS-Based Multi-Sensor Telemetry Node (`FreeRTOS` + `STM32` + `I2C`/`SPI`/`UART`)**
   - **Covers**: `C` (22/24), `RTOS` (12/24), `ARM Cortex-M` (12/24), Device Drivers (12/24), `I2C`/`SPI`/`UART` (10/24), `JTAG`/`SWD` debugging (9/24).
   - **What it proves to interviewers**: You can write non-blocking, interrupt-driven drivers, synchronize tasks safely with queues/mutexes, and debug real hardware buses.
2. **Embedded Linux Edge Gateway / Middleware Service (`C++` + `Linux` + `TCP/IP` + `Python` Test Suite)**
   - **Covers**: `C++` (14/24), `Embedded Linux` (12/24), Networking/`TCP/IP` (11/24), `Python` & Automated Testing (7/24), `Git` (7/24).
   - **What it proves to interviewers**: You can build reliable Linux user-space systems software, handle sockets/concurrency, and write automated `Python` integration tests.
3. **CAN Bus or Wireless (`BLE`/`Wi-Fi`) Actuator/Diagnostic Node**
   - **Covers**: `CAN` (7/24) or `BLE`/`Wi-Fi` (11/24), bare-metal/HAL bring-up (14/24), and fault handling/watchdogs.
   - **What it proves to interviewers**: You understand real-world automotive/IoT/aerospace communication protocols and defensive firmware design.

---

## Phase 4: Differentiators & Interview Prep (Tier 3 + Fundamentals)

- **Automated Testing & CI/CD (7/24, 29%)**: Add unit tests (`Unity` or `GoogleTest`) for your hardware-independent `C`/`C++` logic and run them in GitHub Actions.
- **Safety & Code Quality Awareness (9/24, 38%)**: Learn core `MISRA-C` rules (no dynamic allocation after init, bounded loops, explicit types `<stdint.h>`) — this immediately stands out in automotive, medical, and aerospace interviews.
- **Common Interview Themes**:
  - `C` memory/pointer puzzles (`volatile`, `static`, `const`, endianness, bit manipulation, `sizeof` struct alignment).
  - RTOS concurrency (mutex vs. semaphore, priority inversion, ISR constraints).
  - Protocol debugging ("Your `I2C` sensor isn't ACKing — how do you debug it?").

---

## Self-Assessment Checklist
- [ ] Can write bug-free `C` (pointers, bitfields, ring buffers, state machines) on a whiteboard or in an IDE.
- [ ] Have built and debugged at least one `ARM Cortex-M` project using `FreeRTOS` or `Zephyr` and `I2C`/`SPI`/`UART`.
- [ ] Have cross-compiled and run a `C`/`C++` systems application on `Embedded Linux` (real hardware or QEMU).
- [ ] Can use `JTAG`/`SWD` (`GDB`) and a logic analyzer to diagnose hardware-software integration issues.
- [ ] Have 2–3 clean, documented embedded projects on `GitHub` with unit tests and clear READMEs.
