---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_NAVMESH_BLOCKING_AREA

```c
// 0x289C5B70BC28D030
void _REMOVE_NAVMESH_BLOCKING_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD40A0",
 "calls": 83,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_NAVMESH_BLOCKING_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: script area id (from 0x2C024B662D58A645) -> FUN_144be58d0: area FUN_1413975d0 with flag +0x61 bit 0x10 removes every extension (+0x28/+0x24) whose type check vfunc+0x18(0x6c) is true, then FUN_140f139d0; extension 0x6c is not identified, so the noun is a guess fitting _REMOVE_MOTION_TYPE_ASSET..REMOVE_NAVMESH_BLOCKING_OBJECT"
}
```
