---
ns: PED
aliases: ["_SET_PED_INCAPACITATED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_HEALTH_SEGMENT_ENABLED

```c
// 0x07C52E35B40B2BFB
void _SET_PED_HEALTH_SEGMENT_ENABLED(Ped p0, int segment, BOOL toggle);
```

## Parameters
* **p0**:
* **segment**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BD91E0",
 "calls": 334,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Lazily creates the damage component, then toggles an indexed entry; used as (ped,0,x) right beside SET_PED_CAN_BE_INCAPACITATED(ped,x) in ally and boss setup. 334 call sites. | third blind reading agrees: _SET_PED_HEALTH_DEPLETION_ENABLED"
}
```
