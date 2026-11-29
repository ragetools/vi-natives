---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _IS_OBJECT_GUID_IN_STATE

```c
// 0xE540D30EBBB22BDE
BOOL _IS_OBJECT_GUID_IN_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A891E0",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_IS_OBJECT_GUID_IN_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 16-byte GUID, int -> 14213bfa0 on GUID map DAT_14a922c08, a record state test; callers pass state 2 after 0xBDC5878F83A3A124(guid, 2, ...)"
}
```
