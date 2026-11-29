---
ns: PED
aliases: ["_GIVE_PED_OWNERSHIP_OF_OBJECT"]
confidence: rage.tools exe-behaviour+list
---
## GIVE_PED_PICKUP_OBJECT

```c
// 0xBA8FE47081B718C3
void GIVE_PED_PICKUP_OBJECT(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BCEBC0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(ped, object, bool): ped resolved (FUN_14526e340) and only null-checked, object resolved (FUN_14133bbd0), then object +0x100 bit 4 = !bool; the GTA V command does exactly this (object ambient-prop flag = !UseProceduralAttach, ped only checked, the give itself compiled out); 5 cells fit; helmet/weapon-component/golf/grass candidates do other things"
}
```
