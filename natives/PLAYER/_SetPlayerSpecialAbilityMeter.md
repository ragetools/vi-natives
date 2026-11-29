---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_PLAYER_SPECIAL_ABILITY_METER

```c
// 0x74C5D2DAF356C98E
void _SET_PLAYER_SPECIAL_ABILITY_METER(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04508320",
 "calls": 21,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped CPed, slot, float) -> FUN_144510370: FUN_141248370 slot object at +0x70 + slot*8, then FUN_14282fc10(obj, float); scripts set 1.0 just before _SPECIAL_ABILITY_SET_ACTIVATE(ped, 0) and raise it to 0.25 when 0xCB46515410D66217(ped, 0) (3/1 getter in the GET_PLAYER_ block, 0x4501440) reads below 0.25; meter rests on that call site; sorts SET_PLAYER_SIMULATE_AIMING..SET_PLAYER_TARGETING_MODE"
}
```
