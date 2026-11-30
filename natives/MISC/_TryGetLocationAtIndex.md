---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_AT_INDEX

```c
// 0x8C7E3B143C915291
BOOL _TRY_GET_LOCATION_AT_INDEX(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509890",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450eb10: store 0x149e25720, index checked against count +0x24, walks the swiss-table entries (0x40 bytes) to the Nth and writes its uint key; shared.cs passes the result to 0x1D3E605C8C266E8F (location template)."
}
```
