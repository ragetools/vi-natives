---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_GUID_HANDLE

```c
// 0x21B255C247FD2A6A
BOOL _TRY_GET_GUID_HANDLE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A96840",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_GUID_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, &int) -> bool: FUN_14213b410 keys the guid (FUN_145258940) into map DAT_14a922d08/d10 and returns the pool handle (index<<8 | generation) of the object in pool DAT_14a922ec8; scripts try constant guids in turn and set ped config flags 533/751 when none is found; between 0xF26B and 0x0D46; noun guessed"
}
```
