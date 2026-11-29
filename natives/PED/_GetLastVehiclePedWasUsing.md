---
ns: PED
aliases: ["GET_LOOTING_PICKUP_TARGET_ENTITY"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_LAST_VEHICLE_PED_WAS_USING

```c
// 0x1BAF6545A8D34CFD
Entity _GET_LAST_VEHICLE_PED_WAS_USING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCB520",
 "calls": 1696,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "returns an entity handle from ped component FUN_144dd7540 +0x8a8 (FUN_1402a6520 builds it); scripts call it only when GET_VEHICLE_PED_IS_USING is null, then GET_ENTITY_COORDS and IS_POINT_IN_VOLUME on it; GET_JACK_TARGET < GET_L < GET_MELEE",
 "scripthook_vi_guess": "GET_LOOTING_PICKUP_TARGET_ENTITY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
