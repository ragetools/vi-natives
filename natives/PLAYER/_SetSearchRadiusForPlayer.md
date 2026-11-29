---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_SEARCH_RADIUS_FOR_PLAYER

```c
// 0x3AF152C8B50EC629
void _SET_SEARCH_RADIUS_FOR_PLAYER(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508A00",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_SEARCH_RADIUS_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, float) -> FUN_14450fd00 -> FUN_14352e800: same +0x10c8 object +0x1460 = value; 0xE5D63792B56C6889 resets it (FUN_141d14210); bankheistsetup passes 40.0; word from the model estimate; sorts after 0xF876 and before SET_SPECIAL_ABILITY_MULTIPLIER"
}
```
