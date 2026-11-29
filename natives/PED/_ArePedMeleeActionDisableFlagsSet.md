---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _ARE_PED_MELEE_ACTION_DISABLE_FLAGS_SET

```c
// 0x184592ADA7D46AFB
BOOL _ARE_PED_MELEE_ACTION_DISABLE_FLAGS_SET(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC6C40",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, int[]) -> bool: 144bef450: component 144eda700 (0x2002a) true when every listed index is set in the bitset +0x610, the set _CLEAR_PED_MELEE_ACTION_DISABLE_FLAGS clears with the same array argument; sorts before 0x6598 (the +0x620 twin) and _ATTACH_VOLUME_TO_ENTITY; makes the low ARE_PEDS_ names of 0xAB78/0xEB9D sort wrong"
}
```
