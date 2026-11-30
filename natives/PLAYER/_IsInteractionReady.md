---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_INTERACTION_READY

```c
// 0x127634E91716C1A1
BOOL _IS_INTERACTION_READY(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502FA0",
 "calls": 30,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_INTERACTION_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "interaction handle resolver; true when FUN_144f9fed0 passes, +0x78 == 1 (or bool false), +0x84 == 1 and the user object at +0x1f0 has +0xbd8 == 0; scripts test it with _IS_INTERACTION_GROUP_VALID before running the scene"
}
```
