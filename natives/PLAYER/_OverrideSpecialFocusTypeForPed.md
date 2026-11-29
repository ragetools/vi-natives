---
ns: PLAYER
confidence: rage.tools estimate low
---
## _OVERRIDE_SPECIAL_FOCUS_TYPE_FOR_PED

```c
// 0xD552A25ECFC8B5DD
void _OVERRIDE_SPECIAL_FOCUS_TYPE_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504310",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_OVERRIDE_SPECIAL_FOCUS_TYPE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, int) -> void: FUN_144514dc0 writes the int to +0x110 of FUN_1438be6a0's object for the ped; the one script calls it with 0 right after clearing both 0xD7A5 slots on the same ped; noun follows 0xD7A5, field meaning guessed"
}
```
