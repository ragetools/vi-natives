---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_MISSION_PED_READY

```c
// 0xE990B8F8DBC86F4F
BOOL _IS_MISSION_PED_READY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0120",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_IS_MISSION_PED_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f44a0(ped, bool) could not be read (Ghidra I/O error on two tries); dirtracermallrobbery calls (ped, 1) in a decorator-driven state machine and breaks while false; the name is a placeholder that sorts in BUSYSPINNER_IS_ON..IS_MOVE_BLEND_RATIO_RUNNING"
}
```
