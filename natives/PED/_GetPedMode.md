---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_MODE

```c
// 0xC70D608404473FE8
int _GET_PED_MODE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD3C0",
 "calls": 177,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: returns int +0x14 (0..4) of the move-blend struct FUN_144d9f7c0; setter 0xD1E1C64DF6DEA04F sits between SET_PED_MIN_MOVE_BLEND_RATIO and SET_PED_MONEY and this getter after _GET_PED_MAX_STAMINA, so the stem lies in (MIN_MOVE_BLEND_RATIO, MONEY) (not MENTAL_STATE, not MOOD/MOTION/MOVEMENT); no list name fits (GET_PED_MELEE_ACTION_PHASE, GET_PED_META_OUTFIT_HASH do other things)"
}
```
