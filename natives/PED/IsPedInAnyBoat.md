---
ns: PED
confidence: rage.tools exe-behaviour+list-medium
---
## IS_PED_IN_ANY_BOAT

```c
// 0xF73BB8B4588F1292
BOOL IS_PED_IN_ANY_BOAT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A893F0",
 "calls": 109,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> FUN_144dc0560(ped,0): the vehicle the ped is in or on (FUN_144dc05e0 / FUN_145001f10), true when its type byte +0xFA is 9..11; call sites are water scripts (stalledwatercraft, lifeguardtower, coastguard, hightechfishing) beside IS_ENTITY_IN_WATER/IS_PED_SWIMMING and \"X(ped) && IS_PED_ON_SPECIFIC_VEHICLE(ped, boat)\"; G5 name untaken, Ped->BOOL fits 2>1, sorts inside IS_PED_CARRYING_WEAPON..I"
}
```
