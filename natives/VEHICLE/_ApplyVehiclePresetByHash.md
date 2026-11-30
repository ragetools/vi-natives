---
ns: VEHICLE
aliases: ["_APPLY_VEHICLE_DATA_PRESET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _APPLY_VEHICLE_PRESET_BY_HASH

```c
// 0x6641A3E95C5A9BCF
void _APPLY_VEHICLE_PRESET_BY_HASH(Vehicle p0, Hash preset_hash);
```

## Parameters
* **p0**:
* **preset_hash**:

## Research
```json
{
 "rva": "0x04A7E950",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Vehicle plus hash (0x3B7F2B61 and hashes read from a lookup); 35 call sites in setup code of vehicles. | third blind reading agrees: _APPLY_VEHICLE_PRESET"
}
```
