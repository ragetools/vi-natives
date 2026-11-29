---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_MOBILE_CARRY_ACTIVE

```c
// 0xDEE7A3A2EA5A5AD9
BOOL _IS_MOBILE_CARRY_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0250",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_MOBILE_CARRY_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4310(entity): CDynamicEntity, FUN_144f661b0(e, 1): FUN_144f662d0, then for peds intelligence +0x3c1 bit 0x20 or task 0xd in tree +0x658; scripts accept it in place of GET_CARRIABLE_ENTITY_STATE 4 or 5 on a carried ped; meaning guessed"
}
```
