---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_STORED_ROUTE_TO_COORD

```c
// 0x78E472443269B83F
BOOL _IS_STORED_ROUTE_TO_COORD(int p0, Vector3 p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04503A50",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_STORED_ROUTE_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mode 0/1, Vector3, bool, bool) -> bool: FUN_144515530 builds a target from the coords and tests it with FUN_1413e9150 (mode 0) / FUN_1413e9340 (mode 1), the coord counterparts of 0x8F65 on the same +0x1090 component; one call (0, f_C8, 1, 0) whose result is cached beside a 0x6D02(0, f_C8) route request; BLIP < COORD keeps handler order"
}
```
