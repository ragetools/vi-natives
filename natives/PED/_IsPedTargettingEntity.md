---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_PED_TARGETTING_ENTITY

```c
// 0x85BB783A449A3082
BOOL _IS_PED_TARGETTING_ENTITY(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BD1BB0",
 "calls": 100,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "FUN_144be6e70(ped,entity,bool): true if the ped is aiming (FUN_145268800) and its aim target (FUN_145311f50 -> FUN_1452cd0d0) is the entity, or its melee target (component 0x12) or vehicle weapon target is; between IS_PED_SWIMMING and IS_PED_USING_ACTION_MODE; IS_PLAYER_TARGETTING_ENTITY spelling"
}
```
