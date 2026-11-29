---
ns: LAW
confidence: rage.tools estimate low
---
## _HAS_PED_ENTERED_LAW_AREA

```c
// 0x2C0DA863D96CBF7C
BOOL _HAS_PED_ENTERED_LAW_AREA(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E89090",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_HAS_PED_ENTERED_LAW_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: 143eaec10 ped law component FUN_14053c150, ped position +0x70 converted by 144dc3790 and bounds-checked, then 1410a9d40(law,0)/1410a9d80(.., pos, r, r*r) with r from 0x1498f7ff4/0x1498f7ff8; no call site; meaning guessed"
}
```
