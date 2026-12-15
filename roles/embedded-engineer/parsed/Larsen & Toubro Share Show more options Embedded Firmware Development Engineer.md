# Larsen & Toubro — Embedded Firmware Engineer – AC-DC / DC-DC Power Converters (P21)

- **Source**: `../raw-posts/Semiconductors_and_Silicon/Larsen & Toubro Share Show more options Embedded Firmware Development Engineer.md`
- **Role Level**: Mid / Senior
- **Location / Mode**: Unspecified
- **Experience Required**: 2-8 Years
- **Education**: B.E / B.Tech / M.Tech in Electronics, Electrical, Embedded Systems, Power Electronics

## Must-Have Technical Skills
- End-to-end embedded firmware development and validation for AC-DC rectifiers, DC-DC converters, on-board/off-board chargers, SMPS, and power conversion systems
- Hands-on real-time embedded programming in `C` and `C++`
- Low-level firmware development for TI C2000 (`F2803x`, `F2837x`, `F28004x`, `F28x` series), ARM Cortex-M microcontrollers, and DSP/FPGA targets
- Strong understanding of power electronics control and AC-DC / DC-DC converter control firmware
- Implementing control loops for AC-DC and DC-DC conversion: current loop, voltage loop, PFC control (totem-pole, CCM, interleaved), LLC/DC-DC stage control, soft-start, mode transition, and burst modes
- Designing, tuning, and validating converter control algorithms: AC-DC PFC control (average, peak, digital), DC-DC resonant/LLC control, phase-shifted full bridge, Buck/Boost control, and multi-phase interleaving
- Implementing digital compensators (`PI`, `PID`, feed-forward, `PR`, `PLL`) and using digital control libraries (`TI DCL`, `CMSIS DSP`)
- Developing firmware for `PWM` generation/modules, `ADC` sampling, interrupts, timers, and control timing
- Developing protection and safety logic: `OVP`/`UVP`, `OCP`, `SCP`, over-temperature, soft-switching protection, input/output surge and transient protections, fast fault detection, and safe shutdown algorithms
- Hardware bring-up and real-time debugging alongside hardware engineers (validating gate drivers, power stage behavior, `ADC` sensing circuits) using oscilloscope, power analyzer, and logic analyzer
- Implementing digital communication protocols (`CAN`, `CANopen`, `J1939`, `Modbus`, `RS485`, `Ethernet`, `UART`, `SPI`, `I2C`) and integrating firmware with cloud/`BMS`/controllers as required
- System integration and real-time code optimization for efficiency, dynamic response, `EMI`/`EMC` compliance, start-up/shutdown sequencing, performance, and safety

## Nice-to-Have / Preferred Skills
- Experience with 30+ kW-level converters for EV chargers, ESS, solar inverters, or onboard chargers
- Knowledge of automotive `ISO 26262`, `IEC 61800`, and `IEC 61000` standards
- Exposure to `SiC`/`GaN`-based systems
- Experience with `FPGA` or `RTOS` ("is a plus")

## Languages, Tools, Frameworks & Protocols
- **Languages**: `C`, `C++`
- **Hardware / Platforms / OS**: TI C2000 (`F2803x`, `F2837x`, `F28004x`, `F28x` series), ARM Cortex-M, DSP, `FPGA`, `RTOS` (plus), `TI DCL`, `CMSIS DSP`, `SiC`/`GaN` systems (preferred)
- **Protocols / Standards**: `CAN`, `CANopen`, `J1939`, `Modbus`, `RS485`, `Ethernet`, `UART`, `SPI`, `I2C`, `EMI`/`EMC` compliance; `ISO 26262`, `IEC 61800`, `IEC 61000` (preferred)
- **Tools / Workflows**: `Code Composer Studio` (TI), `Keil`, `IAR`, `STM32Cube`, `MATLAB`/`Simulink` (algorithm simulation), `Git`, `SVN`, `JIRA`, oscilloscope, power analyzer, logic analyzer

## Core Domain & CS Fundamentals
- Power electronics control topologies and digital control loop design (AC-DC PFC, DC-DC resonant/LLC, phase-shifted full bridge, Buck/Boost, multi-phase interleaving)
- Digital compensators and synchronization (`PI`, `PID`, feed-forward, `PR`, `PLL`)
- Real-time deterministic microcontroller firmware (`PWM`, `ADC` sampling, interrupts, timers, control timing)
- Fault protection, transient/surge handling, and safe shutdown sequencing
- Hardware-firmware co-validation (gate drivers, sensing circuits, power stage dynamics) and `EMI`/`EMC`/efficiency optimization

## Soft Skills & Engineering Practices
- End-to-end ownership of firmware development and functionality
- Cross-functional collaboration with hardware engineers for board bring-up and validation
- Hands-on debugging discipline on real hardware
- Technical documentation: firmware architecture, requirements & design specifications, test cases, and validation reports
- Version control (`Git`, `SVN`) and workflow tracking (`JIRA`)

## Key Takeaways / Hidden Expectations
- **Specialized digital power control focus**: This is a power-electronics firmware role centered on AC-DC/DC-DC control loops, digital compensators, `TI C2000`/`ARM Cortex-M` peripherals (`PWM`/`ADC`/timers), and `TI DCL`/`CMSIS DSP` rather than general embedded Linux/RTOS application software.
- **Full-lifecycle lab and safety ownership**: The engineer is expected to take firmware from `MATLAB`/`Simulink` algorithm simulation and low-level `C`/`C++` implementation through benchtop bring-up (oscilloscope, power analyzer, logic analyzer), fault-protection tuning, `EMI`/`EMC` compliance, and formal design/validation documentation.
- **High-power EV & energy domain orientation**: Preferred experience with 30+ kW EV chargers, ESS, solar inverters, `SiC`/`GaN`, `BMS` integration, `J1939`/`CANopen`, and `ISO 26262`/`IEC 61800`/`IEC 61000` indicates production work on high-power, safety-critical conversion hardware.
