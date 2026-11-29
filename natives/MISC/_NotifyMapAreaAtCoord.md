---
ns: MISC
confidence: rage.tools estimate low
---
## _NOTIFY_MAP_AREA_AT_COORD

```c
// 0x99E3B31A96BBCDB7
void _NOTIFY_MAP_AREA_AT_COORD(Vector3 p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C1310",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "MISC::_NOTIFY_MAP_AREA_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f2e80(coords, float, int): FUN_144ec8b40 (as in 0x7F9A), manager FUN_1404c2ba0, FUN_14225e270(position, float, int); shared registers delegate 0x26B62001 just before; meaning guessed"
}
```
