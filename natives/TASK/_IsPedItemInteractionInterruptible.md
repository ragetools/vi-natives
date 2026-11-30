---
ns: TASK
aliases: ["_IS_PED_HOLDING_INVENTORY_ITEM"]
confidence: rage.tools estimate low
---
## _IS_PED_ITEM_INTERACTION_INTERRUPTIBLE

```c
// 0xD0E93B68BF567D00
BOOL _IS_PED_ITEM_INTERACTION_INTERRUPTIBLE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C18180",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_PED_ITEM_INTERACTION_INTERRUPTIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Player-style ped -> 144f3e9a0(id,0,-1) task/held-item record (the one _GET_MOBILE_PHONE_STATE_FOR_PED reads) then 1417898e0(rec,0); shared.cs branches on it for PLAYER_PED_ID; exact item noun a guess"
}
```
