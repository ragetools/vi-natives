---
ns: VEHICLE
aliases: ["_PRESERVE_VEHICLE_FULL_PHYSICS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_ALLOW_DUMMY_CONVERSION

```c
// 0x06F21BD7CCDA4770
void _SET_VEHICLE_ALLOW_DUMMY_CONVERSION(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A8C650",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Vehicle base component (shared with SET_VEHICLE_LIVERY) +0x10 bit 0x100 atomically set/cleared; a caller passes !toggle right after SET_DISABLE_SUPERDUMMY(veh, toggle); bit meaning guessed. | third blind reading agrees: _SET_VEHICLE_ALLOW_DUMMY_PHYSICS"
}
```
