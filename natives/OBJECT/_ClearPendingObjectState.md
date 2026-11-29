---
ns: OBJECT
confidence: rage.tools estimate low
---
## _CLEAR_PENDING_OBJECT_STATE

```c
// 0xB80152FBA17FCA26
void _CLEAR_PENDING_OBJECT_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC86C0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_CLEAR_PENDING_OBJECT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object handle (CObject 0x9CEC50B6 via FUN_14133bbd0) -> vfunc +0x78 with the handle, then FUN_145335670/FUN_1426561b0 drop an entry from the pointer-keyed map at DAT_14a9ec920; called on robbery props before FREEZE/collision setup; what is cleared is unknown; sorts CLEAR_PED_WETNESS < it < _CLEAR_PERSCHAR_OUTFIT"
}
```
