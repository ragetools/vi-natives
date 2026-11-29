---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _IS_PED_HOLDING_WEAPON_AT_ATTACH_POINT

```c
// 0xF7B925104D03C73F
BOOL _IS_PED_HOLDING_WEAPON_AT_ATTACH_POINT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A89390",
 "calls": 429,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped,int) -> FUN_14213bf50 -> FUN_144ef64c0(ped+0x20, ped+0x9c, n): n masked by 0x60F (attach points 0,1,2,3,9,10 = hand and gun slots) indexes a slot table +0x88+idx*0x28 and returns whether an object sits there; 420/429 calls pass 0 as \"if !X(ped,0) SET_CURRENT_PED_WEAPON(GET_BEST_PED_WEAPON)\"; sorts IS_PED_CARRYING_WEAPON..IS_PED_IN_ANY_BOAT (next handler)"
}
```
