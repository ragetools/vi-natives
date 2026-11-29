---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_BLIP_SUPPRESSION_AREA

```c
// 0x100DBD1AE690A29E
void _SET_BLIP_SUPPRESSION_AREA(Vector3 p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2B10",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MAP::_SET_BLIP_SUPPRESSION_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444ef130(vector, float) -> FUN_14225fe20(FUN_1422d33d0(), &vec, f): stores an area on a map manager; reset with (default vector, 0); must sort before _SET_BLIP_TYPE_ENABLED; meaning a guess"
}
```
