---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_KNOCKOUT_SOURCE

```c
// 0x1A1EA23ED253F291
Entity _GET_PED_KNOCKOUT_SOURCE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCD040",
 "calls": 53,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "PED::_GET_PED_KNOCKOUT_SOURCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, &weapon hash) -> entity: FUN_1437ffa10 reads the damage record of component FUN_1451e6790 (source FUN_14146d7d0, weapon FUN_14146d8a0, vehicle -> driver, weapon 0xA7C6FE59 special-cased); scripts compare the result with PLAYER_PED_ID beside WAS_PED_KNOCKED_OUT"
}
```
