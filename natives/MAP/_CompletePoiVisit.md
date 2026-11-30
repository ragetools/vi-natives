---
ns: MAP
confidence: rage.tools estimate low
---
## _COMPLETE_POI_VISIT

```c
// 0x29CCF77C6C3D946A
void _COMPLETE_POI_VISIT(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0445CF80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_COMPLETE_POI_VISIT",
 "estimate_confidence": "low",
 "estimate_evidence": "thunk to 142b391b0: under lock 147bd78e0 finds the 64-bit key in POI map 147bd79a8 and removes/updates its entry; shared.cs calls it on stored POI keys"
}
```
