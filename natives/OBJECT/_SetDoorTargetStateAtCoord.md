---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DOOR_TARGET_STATE_AT_COORD

```c
// 0x5FADB2F0AE3EEE7D
void _SET_DOOR_TARGET_STATE_AT_COORD(Any p0, float p1, BOOL p2, Vector3 p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03CD6FE0",
 "calls": 31,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_TARGET_STATE_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_142c180c0: as 0x3A20 but mode 5 and FUN_143ae9720 (FUN_14121af30 with the position); ratio 1.0 and a ped's coords at call sites; sorts after 0x63A4 and before the SET_ENCODED / SET_ENTITY_* handlers"
}
```
