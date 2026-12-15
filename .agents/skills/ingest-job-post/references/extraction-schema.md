# Job Post Extraction Schema

Every file in `roles/<role-slug>/parsed/<company-slug>.md` must follow this structure so cross-company aggregation is accurate and consistent.

```markdown
# <Company Name> — <Exact Job Title>

- **Source**: `../raw-posts/<filename>`
- **Role Level**: <!-- Intern / Junior / Mid / Senior / Unspecified -->
- **Location / Mode**: <!-- e.g., Bengaluru (Hybrid) / Remote / Unspecified -->
- **Experience Required**: <!-- e.g., 2-4 years / 0-2 years / Unspecified -->
- **Education**: <!-- e.g., B.Tech/BE in ECE/CS or equivalent / Unspecified -->

## Must-Have Technical Skills
- <!-- Exact skills explicitly marked required / minimum qualifications -->

## Nice-to-Have / Preferred Skills
- <!-- Skills marked preferred, bonus, or "plus" -->

## Languages, Tools, Frameworks & Protocols
- **Languages**: <!-- e.g., C, C++, Python -->
- **Hardware / Platforms / OS**: <!-- e.g., ARM Cortex-M, STM32, FreeRTOS, Embedded Linux -->
- **Protocols / Standards**: <!-- e.g., SPI, I2C, UART, CAN, BLE -->
- **Tools / Workflows**: <!-- e.g., Git, JTAG/SWD, Oscilloscope, Logic Analyzer, CMake -->

## Core Domain & CS Fundamentals
- <!-- e.g., Interrupt handling, DMA, memory-mapped I/O, RTOS scheduling, pointers/memory management -->

## Soft Skills & Engineering Practices
- <!-- e.g., Cross-functional collaboration, code reviews, debugging, documentation -->

## Key Takeaways / Hidden Expectations
- <!-- 2-3 concise bullets on what this company *really* cares about based on responsibilities & phrasing -->
```

## Normalization Rules
- Use canonical skill names where obvious (e.g., normalize "C programming" -> `C`, "Git/GitHub" -> `Git`), while keeping specific variants when meaningful (e.g., `FreeRTOS` vs `Embedded Linux`).
- If a section has nothing mentioned in the posting, write `- None specified`.

