---
ns: GRAPHICS
aliases: ["REMOVE_NAMED_MODEL_SWAP"]
confidence: rage.tools exe-ghidra-consensus
---
## _REMOVE_PARTICLE_FX_FROM_MODEL

```c
// 0xB8A42C02BB9A3C2E
void _REMOVE_PARTICLE_FX_FROM_MODEL(Any key);
```

## Parameters
* **key**:

## Research
```json
{
 "rva": "0x03C11280",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Removes a 64-bit key from the 24-byte-entry list at 0x147bc4f20 (sorted or unsorted mode); helpers shared with REMOVE_MODEL_HIDE/SWAP and REMOVE_PARTICLE_FX_FROM_ENTITY; one loop over 33 constants in story000. Noun forced by the FROM_ENTITY..IN_RANGE window. | blind second reading: _REMOVE_PARTICLE_FX_FROM_REGISTRY"
}
```
