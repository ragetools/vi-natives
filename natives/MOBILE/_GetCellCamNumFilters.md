---
ns: MOBILE
confidence: rage.tools estimate low
---
## _GET_CELL_CAM_NUM_FILTERS

```c
// 0x82ED7FBC8826B3C3
int _GET_CELL_CAM_NUM_FILTERS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13230",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MOBILE::_GET_CELL_CAM_NUM_FILTERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 144c20170: task 0x1cd -> 14308ef70(+0x248), the count of list A, read with 0x19A0 at every call; sorts after 0x94DE"
}
```
