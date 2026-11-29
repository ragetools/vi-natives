---
ns: LAW
confidence: rage.tools estimate low
---
## _DISCARD_CRIMES_OF_PED

```c
// 0x26C0FED09E467C98
void _DISCARD_CRIMES_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E83C20",
 "calls": 92,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_DISCARD_CRIMES_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> component via 140d01e10(+0x9c): +0x5d38 = game time (DAT_14a955174), 141abea90 reset; then 145828ee0 calls 141abe910(mgr, ped) for every manager in DAT_14ab767f0 (count DAT_14ab76970); scripts call it right after CLEAR_PLAYER_WANTED_LEVEL or _SET_DISABLE_PLAYER_WANTED_LEVEL; bracket DESTROY_ITEMSET..DOES_ITEM_HAVE_VALID_BASE"
}
```
