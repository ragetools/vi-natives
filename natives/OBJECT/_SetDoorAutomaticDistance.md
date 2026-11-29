---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DOOR_AUTOMATIC_DISTANCE

```c
// 0xDD9AF6E8DA22B212
void _SET_DOOR_AUTOMATIC_DISTANCE(Any p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6D00",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_AUTOMATIC_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: door id -> door component (FUN_142c13020) +0x40 -> FUN_1457bc870 stores a half float at +0xE0 capped by +0xE2; scripts set it on two global doors from one global float; distance is a guess; sorts before _SET_DOOR_FLAG"
}
```
