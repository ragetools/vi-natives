---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPT_OBJECT_DATA

```c
// 0xA639BE0BAF3CDDB1
void _SET_SCRIPT_OBJECT_DATA(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C15F70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_OBJECT_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script object handle from 0xDF8574FFC713A109) -> 143c23e70 marks the heap cell and calls 142afeec0 (compound-code range), which reads the object's +8/+0x18 data; one call site (shared, cleanup of p0->f_58); meaning unknown"
}
```
