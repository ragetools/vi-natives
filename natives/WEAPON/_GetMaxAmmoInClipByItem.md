---
ns: WEAPON
confidence: rage.tools exe-ghidra-medium
---
## _GET_MAX_AMMO_IN_CLIP_BY_ITEM

```c
// 0xA5B2BE144B19336C
int _GET_MAX_AMMO_IN_CLIP_BY_ITEM(Ped p0, int itemKey);
```

## Parameters
* **p0**:
* **itemKey**:

## Return value

## Research
```json
{
 "rva": "0x04A84160",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Uses the GET_MAX_AMMO_BY_TYPE item context (141899960/1418999c0) then the clip routine 140bff460 shared with GET_MAX_AMMO_IN_CLIP; shared loops a weapon item list for PLAYER_PED_ID taking the smallest value.",
 "estimate": "WEAPON::_GET_MAX_AMMO_IN_CLIP_BY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, item key) -> int: same item table DAT_14aae38b8 and 141899960 context as GET_MAX_AMMO_BY_TYPE, then the clip routine 140bff460; shared uses it in the same function as 0x8110F5FB7875F2D7"
}
```
