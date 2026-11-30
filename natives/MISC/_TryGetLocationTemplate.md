---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_TEMPLATE

```c
// 0x1D3E605C8C266E8F
BOOL _TRY_GET_LOCATION_TEMPLATE(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509F50",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_TEMPLATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450dc80: store DAT_149e25720 entry by id, out = qword +0x18; scripts call it on every id from 0x8C7E/0x45E7/0x65C6 and pass the value as the type to construct (compared with hash 0xA46FAA0E1AFF04C3)."
}
```
