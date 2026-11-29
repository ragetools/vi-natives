---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_VISIT_OF_TERRITORY

```c
// 0x5B04A4E43A3A5641
void _REMOVE_VISIT_OF_TERRITORY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C11740",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_VISIT_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, id): thunk 142afaea0: if compound record +0x28 == id, zeroes +0x28/+0x2c and posts compound event 2 (145cc9da0); the data is set by 0x1790CCB4DF2EC0CF (ADD_V range after ADD_VEG_MODIFIER_ZONE) and read by 0xF775 (_GET_PROPERTY_DATA_OF_TERRITORY); noun guessed, must sort after REMOVE_VEHICLE_CREW_EMBLEM"
}
```
