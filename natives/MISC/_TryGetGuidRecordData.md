---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_GUID_RECORD_DATA

```c
// 0x0D46664DF32F38CB
BOOL _TRY_GET_GUID_RECORD_DATA(Entity p0, Any* p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A969C0",
 "calls": 16,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_GUID_RECORD_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, &int, &bool, &bool) -> bool: FUN_144a99060 keys the guid into map DAT_14a922c08/c10, returns record int +100 (nonzero) and bytes +0x68/+0x69, else zeros; story scripts call it on popped list items; after 0x21B2, before 0xF99B; words guessed"
}
```
