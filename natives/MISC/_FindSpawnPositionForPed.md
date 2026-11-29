---
ns: MISC
confidence: rage.tools estimate low
---
## _FIND_SPAWN_POSITION_FOR_PED

```c
// 0x1A48DC6DBBEB4543
BOOL _FIND_SPAWN_POSITION_FOR_PED(Any* p0, Entity p1, Vector3 p2, float p3, int p4, BOOL p5, BOOL p6, BOOL p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Return value

## Research
```json
{
 "rva": "0x03C18F90",
 "calls": 7,
 "arg_cells": 10,
 "return_cells": 1,
 "estimate": "MISC::_FIND_SPAWN_POSITION_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&out, ped, vector, float, int kind 2/7/11/12/16, BOOL, BOOL, delegate) -> 145c042e0 returns BOOL; story000 uses a perschar ped with radius 1000.0, and kinds 11/12 with a System.Delegate callback; the search purpose is unverified; FIND_ELEVATOR_AT_COORDS < x < 0xB893 < FORCE_MAP_STATE_CHANGES_THIS_FRAME"
}
```
