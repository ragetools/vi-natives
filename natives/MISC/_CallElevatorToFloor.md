---
ns: MISC
confidence: rage.tools estimate low
---
## _CALL_ELEVATOR_TO_FLOOR

```c
// 0x7B2271320C996713
void _CALL_ELEVATOR_TO_FLOOR(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C189C0",
 "calls": 98,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_CALL_ELEVATOR_TO_FLOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (elevator hash, floor, BOOL): FUN_141979cb0 finds the elevator definition, FUN_142c0ff60 gets the floor record (142c0ffc0) and queues request type 3 (FUN_142bed820); floors 0..5; differs from the existing _SUMMON_ELEVATOR_TO_FLOOR by request type; address run _ATTACH_SCRIPT_AREA_TO_ENTITY.._CLEAR_ALL_SCRIPT_AREA_EVENT_TRIGGERS"
}
```
