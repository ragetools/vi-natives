---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_COMBAT_GOAL

```c
// 0xBF2AA3CD5056E70C
unsigned int _GET_PED_COMBAT_GOAL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2AA0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> hash: ped component (14526f780) +0x1be8 object +0x20; 0x03A7 calls 0x8CC3(ped, goal) then tests this == goal, so it is that setter's getter; 0x8CC3 resolves its hash with 140a0f4b0, the lookup 0x4EB1 tests and scripts pair with the combat-goal TAG natives; GOAL sorts between _GET_PED_COMBAT_ATTRIBUTE and GET_PED_COMBAT_MOVEMENT"
}
```
