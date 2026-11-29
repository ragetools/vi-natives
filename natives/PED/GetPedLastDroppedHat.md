---
ns: PED
aliases: ["_GET_PED_LAST_DROPPED_HAT"]
confidence: rage.tools estimate medium
---
## GET_PED_LAST_DROPPED_HAT

```c
// 0x625203BDE08EB185
Entity GET_PED_LAST_DROPPED_HAT(Entity p0);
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
 "estimate": "PED::GET_PED_LAST_DROPPED_HAT",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_PED_IS_BEING_GRAPPLED < GET_PED_IS_DOING_COMBAT_ROLL < GET_PED_IS_FOLLOWING_PED < GET_PED_IS_GRAPPLING < GET_PED_LAST_DROPPED_HAT < GET_PED_LASSO_HOGTIE_FLAG < GET_PED_MAX_HEALTH < GET_PED_MAX_STAMINA < GET_PED_MONEY; ped -> object: comp FUN_144eda820 id resolved in pool DAT_14abbe2e8, handle by FUN_140445690; scripts keep it as pedLastDroppedHat and match"
}
```
