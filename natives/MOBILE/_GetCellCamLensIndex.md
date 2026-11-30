---
ns: MOBILE
confidence: rage.tools exe-ghidra-medium
---
## _GET_CELL_CAM_LENS_INDEX

```c
// 0x94DEE5E8B9DAF941
int _GET_CELL_CAM_LENS_INDEX(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C131D0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> cell-cam task 0x1cd int +0x270; read with 0xED52 (count of the same list) after 0x954E/0x6B35 checks; second index list of the camera task, noun a guess.",
 "estimate": "MOBILE::_GET_CELL_CAM_LENS_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 144c201c0: task 0x1cd +0x270 int; shown as (it+1) with 0xED52's count under label 0x4C037B15; index of list B; must sort after 0x19A0 and before 0x82ED; noun a guess"
}
```
