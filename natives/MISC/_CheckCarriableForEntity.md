---
ns: MISC
confidence: rage.tools estimate low
---
## _CHECK_CARRIABLE_FOR_ENTITY

```c
// 0x1AF16A33F5E8CA9A
Any _CHECK_CARRIABLE_FOR_ENTITY(Any p0, Entity p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E82DF0",
 "calls": 7,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_CHECK_CARRIABLE_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "instantiates script type 0x085F126B3EB7DAED and fills it from a resolved ped and entity; scripts pass (GET_ENTITY_MODEL(e), PLAYER_PED_ID(), e) and bail when the result is 0 (hunter contact)"
}
```
