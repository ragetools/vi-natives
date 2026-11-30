---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_LINKED_AT_INDEX

```c
// 0x65C66DBA6C3C6A4B
BOOL _TRY_GET_LOCATION_LINKED_AT_INDEX(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x04509D70",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_LINKED_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "Twin of 0x45E7: same store DAT_149e25720, lookup returns entry +4 (second array); out = data[index] in range; scripts bound by 0xE074(id,key) and pass the result to 0x1D3E."
}
```
