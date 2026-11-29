---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _FIRE_TARGETED_WORLD_EVENT

```c
// 0x17CA47EA4F65C03E
void _FIRE_TARGETED_WORLD_EVENT(int p0, int p1, int p2, int p3, Entity p4);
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
 "rva": "0x044BE030",
 "calls": 18,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_FIRE_TARGETED_WORLD_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6de0 -> FUN_1444f6d10(FUN_141d85980, hash, optBool, optHash, optInt, id): same dispatcher as 0xE16D (_FIRE_SCRIPT_WORLD_EVENT, builder FUN_14262c320) with another message builder; -1 marks absent fields; only in shared; must sort after E16D's name"
}
```
