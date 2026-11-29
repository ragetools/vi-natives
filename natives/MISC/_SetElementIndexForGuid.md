---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ELEMENT_INDEX_FOR_GUID

```c
// 0x2476D3254738006C
void _SET_ELEMENT_INDEX_FOR_GUID(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F300",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_ELEMENT_INDEX_FOR_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, int16) -> 145258940 key -> 142b2fad0 stores it in map DAT_14a922cf8/d00, the value _GET_ELEMENT_INDEX_FROM_GUID (0x88F0FDBEF5048BA8) returns; gamemodes writes getter(g) +/- 250, 500 or 1000, so the getter's noun (index) is doubtful; bracket after _SET_DRIVING_, before 0x23E8 _SET_EMERGENCY_LIGHTS_STATE"
}
```
