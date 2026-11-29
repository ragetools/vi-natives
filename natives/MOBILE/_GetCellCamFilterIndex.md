---
ns: MOBILE
confidence: rage.tools estimate low
---
## _GET_CELL_CAM_FILTER_INDEX

```c
// 0x19A0C5033BDC7EBE
int _GET_CELL_CAM_FILTER_INDEX(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13170",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MOBILE::_GET_CELL_CAM_FILTER_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 144c20210: task 0x1cd (140a6c470) +0x274 int; gamemodes shows (it+1) and 0x82ED's count as text through _CREATE_LOCALIZED_TEXT(0, 0x967E2A52, {n, m}); index of list A; between 0x3C83 and GET_CLOSEST_OBJECT_OF_TYPE; noun a guess"
}
```
