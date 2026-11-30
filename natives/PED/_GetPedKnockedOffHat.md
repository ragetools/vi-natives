---
ns: PED
aliases: ["_GET_PED_LAST_DROPPED_HAT", "GET_PED_LAST_DROPPED_HAT"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PED_KNOCKED_OFF_HAT

```c
// 0x625203BDE08EB185
Object _GET_PED_KNOCKED_OFF_HAT(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD0D0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "Returns the object handle stored in ped component 0x20 (object pool); third-party dump calls it _GET_PED_LAST_DROPPED_HAT but that sorts after GET_PED_LASSO_HOGTIE_FLAG, so a K... name; scripts compare it with a picked-up prop.",
 "estimate": "PED::GET_PED_LAST_DROPPED_HAT",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_PED_IS_BEING_GRAPPLED < GET_PED_IS_DOING_COMBAT_ROLL < GET_PED_IS_FOLLOWING_PED < GET_PED_IS_GRAPPLING < GET_PED_LAST_DROPPED_HAT < GET_PED_LASSO_HOGTIE_FLAG < GET_PED_MAX_HEALTH < GET_PED_MAX_STAMINA < GET_PED_MONEY; ped -> object: comp FUN_144eda820 id resolved in pool DAT_14abbe2e8, handle by FUN_140445690; scripts keep it as pedLastDroppedHat and match"
}
```
