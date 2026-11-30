---
ns: VEHICLE
aliases: ["_CLEAR_MAX_VEHICLE_DENSITY_MULTIPLIER"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_PARKED_VEHICLE_DENSITY_MULTIPLIER

```c
// 0xEDDCDDDD92A5C845
void _CLEAR_PARKED_VEHICLE_DENSITY_MULTIPLIER();
```

## Research
```json
{
 "rva": "0x04A7FB90",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "Writes 1.0 to global DAT_14a4a7d24, a cap in the vehicle-generator density formula also written by CLEAR_VEHICLE_GENERATOR_AREA_OF_INTEREST; scripts call it in cleanup with that native and _CLEAR_AMBIENT_VEHICLE_RANGE_MULTIPLIER. | blind second reading: _CLEAR_PARKED_VEHICLE_DENSITY_MULTIPLIER"
}
```
