---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_IS_CARRIABLE_BLOCKED_FOR_PED

```c
// 0x3822B391DCEA772F
BOOL _GET_IS_CARRIABLE_BLOCKED_FOR_PED(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BE870",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "TASK::_GET_IS_CARRIABLE_BLOCKED_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6110(entity, ped, bool) -> FUN_14530f130: object only (type +0x30 == 4); true when the item is busy (FUN_14059ed10, the test 0x744F reads) or its owner handle (item component +0x2e8) is not the ped, or registry DAT_14ab7f650 record flag +0xa4 & 0x10; dumpsterped skips items when 0x744F or this holds; must sort before GET_IS_CARRIABLE_ENTITY"
}
```
