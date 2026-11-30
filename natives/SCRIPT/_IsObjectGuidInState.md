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
 "estimate_evidence": "Same GUID map DAT_14a922c08 lookup as 0xEADD, then a state test of the record for the int (14213bfa0); scripts call it with 2 after 0xBDC5878F(guid,2,...) and with 0 after CAN_PERSCHAR_OWNERSHIP_BE_CLAIMED, bailing when false."
}
```
