# Memory and computational budget

`ml_report_footprint` reports archive text/data/bss using the selected toolchain's size.
Archive totals are not linked application size and omit caller-owned stack/workspaces.

ARM fixture: build/arm-cortex-m4/tests/smoke/consumer.map and generated .su files.
Record linked text/data/bss separately from archive totals. .su values are per function,
not whole-program worst-case stack. Future components must document sizeof(storage),
caller workspace, bounded call-chain stack, code size and operation counts for concrete
shapes and scalar types. Hardware timing requires measurements on the selected board.
