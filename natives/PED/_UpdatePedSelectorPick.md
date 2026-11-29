---
ns: PED
confidence: rage.tools estimate low
---
## _UPDATE_PED_SELECTOR_PICK

```c
// 0x76570C38C86DF1F3
void _UPDATE_PED_SELECTOR_PICK(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17DC0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_UPDATE_PED_SELECTOR_PICK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int) -> 1424bc5d0: looks up a record by the int (1424bc6d0), builds a 0x130-byte request and applies it to a ped component (144e6ea40/144e6e9f0, 1404b8950 priority 0x8000); gamemodes passes the selected list entry, else calls 0x9969(ped) to reset; same code module as _CAN_PED_USE_MOBILE_PHONE (1424bc770)"
}
```
