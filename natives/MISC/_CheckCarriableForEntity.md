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
 "estimate_evidence": "confidence:low: (object, CPed, Entity) -> object: 0x143eb8aa0 gets script type 0x085F126B3EB7DAED from the thread type map (+0x248, as 030D), instantiates it (0x140aeb590(0, 10, type)) and fills it from the ped (0x14526e340) and entity (0x140350170); follows the earlier estimate's noun, unverified"
}
```
