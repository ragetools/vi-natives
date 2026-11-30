---
ns: OBJECT
confidence: rage.tools estimate low
---
## _CLEAR_PENDING_OBJECT_STATE

```c
// 0xB80152FBA17FCA26
void _CLEAR_PENDING_OBJECT_STATE(Object p0);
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
 "estimate_evidence": "(object): resolves the object, calls vfunc +0x78 with its handle, then drops the entry for it from the pointer-keyed map at 14a9ec920 (as CLEAR_POP_CONTROL_SPHERE's helper does)"
}
```
