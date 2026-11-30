---
ns: MOBILE
confidence: rage.tools exe-ghidra-medium
---
## _GET_CELL_CAM_NUM_FILTERS

```c
// 0x82ED7FBC8826B3C3
int _GET_CELL_CAM_NUM_FILTERS(Ped p0);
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
 "evidence": "ped -> cell-cam task 0x1cd: list +0x248 count (+0xc), 0 when absent; always read right after 0x19A0's index.",
 "estimate": "MOBILE::_GET_CELL_CAM_NUM_FILTERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 144c20170: task 0x1cd -> 14308ef70(+0x248), the count of list A, read with 0x19A0 at every call; sorts after 0x94DE"
}
```
