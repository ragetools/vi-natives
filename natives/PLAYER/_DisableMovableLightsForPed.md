---
ns: PLAYER
confidence: rage.tools estimate low
---
## _DISABLE_MOVABLE_LIGHTS_FOR_PED

```c
// 0xE9017602FFA7F6F6
void _DISABLE_MOVABLE_LIGHTS_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FE2C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_DISABLE_MOVABLE_LIGHTS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> FUN_14451a4d0: entity type 3 required, FUN_1423625b0 removes every entry keyed by the ped handle from DAT_14a02d000 list +0x3C/+0x40 (FUN_1423601e0); 0xC69645F312B47851 adds it back (scripts pick one on a bool); same manager as 0x901C; sorts DISABLE_AMBIENT_ROAD_POPULATION < x < 0x4B82 < DISABLE_PLAYER_FIRING"
}
```
