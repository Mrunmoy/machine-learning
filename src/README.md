# Production components

Production components will live here. Each component has public headers under
`include/ml/<component>/`, a README describing its contract, and co-located `tests/`.
Consumers link through `ml::<component>` CMake targets.
