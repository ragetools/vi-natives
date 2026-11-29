---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_JUMP_TO_COORDS

```c
// 0x28F4896160DE2579
void _SET_PERSCHAR_JUMP_TO_COORDS(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDAD20",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_JUMP_TO_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar,vector): FUN_144bdfc10: resolver FUN_140445600, runtime object +0x40; when every coordinate is below 100000 FUN_142857a80 -> FUN_140e8fec0 stores a position request at +0xd0 with priority 6 (only if current priority +0xc8 <= 6) and heading 0; one call, coords from 0xA84D8DCE8C50DBB3 (tag transform); bracket 0x74F8 (_SET_PERSCHAR_INVINCIBLE low) < x < 0x98EC (_SET_PERSCHAR"
}
```
