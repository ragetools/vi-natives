---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ENABLE_MOVABLE_LIGHTS_FOR_PED

```c
// 0xC69645F312B47851
void _ENABLE_MOVABLE_LIGHTS_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FE6B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_ENABLE_MOVABLE_LIGHTS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> FUN_14451a250: entity type 3 required, FUN_142362250(DAT_14a02d000, ped) adds the ped to list +0x3C/+0x40; inverse of 0xE901 at the same call site (a bool picks); sorts after ENABLE_AMBIENT_ROAD_POPULATION and before 0x340C"
}
```
