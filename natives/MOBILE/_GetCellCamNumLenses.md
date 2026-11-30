---
ns: MOBILE
confidence: rage.tools exe-ghidra-medium
---
## _GET_CELL_CAM_NUM_LENSES

```c
// 0xED5232186B69FB6C
int _GET_CELL_CAM_NUM_LENSES(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13290",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> cell-cam task 0x1cd: int +0x25c when list +0x248 exists, else 0; always read right after 0x94DE's index.",
 "estimate": "MOBILE::_GET_CELL_CAM_NUM_LENSES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 144c20110: task 0x1cd -> 14308ee60(+0x248, +0x25c), the count of list B, read with 0x94DE at every call; last before GET_CLOSEST_OBJECT_OF_TYPE"
}
```
