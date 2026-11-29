---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_OBJECT_ITEM_ID

```c
// 0xD74DEAB640ACE9DC
Any _GET_OBJECT_ITEM_ID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BF220",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_OBJECT_ITEM_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f58d0(entity) -> i64: CDynamicEntity, FUN_142ffa470: record of the world-item registry DAT_14ab7f650 (FUN_144fa4cb0, the registry 0x3822 also reads) field +0x20, 0 when none; shared tests it nonzero; sorts right after _GET_OBJECT_ITEM_HASH (I > H) and before GET_PED_*"
}
```
