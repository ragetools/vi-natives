---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _REMOVE_PERSCHAR_PED

```c
// 0x115D54F1C14FDA93
BOOL _REMOVE_PERSCHAR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8F280",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_REMOVE_PERSCHAR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool via 1427c62f0 (perschar code); scripts pass a perschar's ped (_GET_PERSCHAR_PED_INDEX, tag getters); sorts before REPORT_CRIME"
}
```
