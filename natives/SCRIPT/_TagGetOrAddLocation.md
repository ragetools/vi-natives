---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_OR_ADD_LOCATION

```c
// 0xE0A3C79332FCC599
BOOL _TAG_GET_OR_ADD_LOCATION(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04466E80",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_OR_ADD_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope) -> 144474f70 -> 1429f90f0: the family find-or-add on scope list +0x190/+0x198 (stride 0x10, data via 1429f96f0), state 2, job 2; type unidentified, must sort between ITEM and PED"
}
```
