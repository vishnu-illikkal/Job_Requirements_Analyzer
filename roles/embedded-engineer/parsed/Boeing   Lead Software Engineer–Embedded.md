# Boeing — Lead Software Engineer–Embedded

- **Source**: `../raw-posts/Aerospace_and_Space_Tech/Boeing   Lead Software Engineer–Embedded.md`
- **Role Level**: Senior (Lead / Individual Contributor)
- **Location / Mode**: Bangalore, India (Mode unspecified)
- **Experience Required**: 12+ years (with significant focus on virtualization, emulation, or embedded systems)
- **Education**: Bachelor's Degree or equivalent required

## Must-Have Technical Skills
- QEMU development, extension, and debugging: device models and system/platform-level emulation (ARM, PPC, x86, or other architectures), user- and system-level code paths, QEMU source tree, build system, monitor, and GDB integration
- Hypervisor development and integration (KVM, Xen, or Hyper-V): virtualization primitives, VMM architecture, and paravirtualized device models
- Linux kernel programming: developing kernel drivers, virtual/paravirtual drivers, subsystems, core kernel patches, kernel builds, and module development
- Expert-level C programming: production-quality code, memory management, concurrency, low-level bit manipulation, and performance-aware coding
- Low-level debugging across firmware, boot loaders, kernels, and drivers using QEMU debugging facilities (GDB remote debug stub, QEMU monitor, logging, dynamic tracing), kernel debuggers (`KGDB`, `perf`), and hardware debug tools
- Embedded domain expertise: boot flows (`U-Boot`, `GRUB`), firmware (`UEFI`, `BIOS`), cross-compilation toolchains, linker scripts, BSP bring-up, and constrained resource environments
- Validation, testing, and CI: building automated test harnesses (unit, integration, and system-level regression tests) for virtualization and embedded software, including familiarity with hardware-in-the-loop (`HIL`) and CI practices

## Nice-to-Have / Preferred Skills
- Bachelor of Science degree in engineering, engineering technology (including manufacturing engineering technology), chemistry, physics, mathematics, data science, or computer science with 9+ years of related work experience; OR Bachelor's degree with 13+ years of directly related work experience; OR 17+ years of related, relevant experience
- Upstreaming features and fixes to QEMU where appropriate

## Languages, Tools, Frameworks & Protocols
- **Languages**: `C`
- **Hardware / Platforms / OS**: `Linux` (kernel), `QEMU`, `KVM`, `Xen`, `Hyper-V`, `ARM`, `PowerPC (PPC)`, `x86`, `SoC`, `U-Boot`, `GRUB`, `UEFI`, `BIOS`
- **Protocols / Standards**: None specified
- **Tools / Workflows**: `GDB` (remote debug stub), `QEMU monitor`, `KGDB`, `perf`, dynamic tracing, cross-compilation toolchains, linker scripts, `HIL` (hardware-in-the-loop), CI (Continuous Integration)

## Core Domain & CS Fundamentals
- Hardware emulation and platform virtualization (device modeling, VMM architecture, paravirtualized I/O)
- Memory management, memory models, concurrency, and low-level bit manipulation
- Performance profiling and optimization across virtualized stacks (I/O, interrupt handling, memory model)
- Firmware, bootloader, and BSP bring-up in resource-constrained embedded environments
- Operating system and Linux kernel/driver internals

## Soft Skills & Engineering Practices
- Technical leadership as a senior IC: mentoring junior engineers, leading technical reviews, and driving architecture/design discussions
- Cross-functional collaboration with embedded firmware, platform, and software teams to reproduce hardware bugs in emulation and validate fixes
- Strong written and verbal communication: producing technical design documents, runbooks, and reproducible bug reports/test cases
- Automated regression testing and CI discipline

## Key Takeaways / Hidden Expectations
- **Virtual platforms over physical hardware bring-up**: Although titled "Lead Software Engineer–Embedded," the core focus is building and optimizing QEMU device models, hypervisors (KVM/Xen), and virtual platforms so firmware/OS teams can bring up software and reproduce hardware bugs in emulation.
- **Deep Linux kernel + upstream QEMU fluency**: Candidates are expected to be comfortable working directly inside the QEMU source tree, Linux kernel internals, and low-level debugging tools (`GDB` stub, `KGDB`, `perf`) at an expert `C` level.
- **Full-lifecycle IC ownership**: Boeing expects a senior individual contributor who pairs low-level systems implementation with validation/HIL test harness automation, documentation/runbooks, and mentorship of junior engineers.
