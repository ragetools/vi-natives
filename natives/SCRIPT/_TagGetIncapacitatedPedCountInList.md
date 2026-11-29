---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_INCAPACITATED_PED_COUNT_IN_LIST

```c
// 0x101DC030D715D333
int _TAG_GET_INCAPACITATED_PED_COUNT_IN_LIST(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044669A0",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_INCAPACITATED_PED_COUNT_IN_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (list, flags) -> 144475c40: ped list (0x34D90761); for each member resolved by 142a05390 counts 144471370(ent, flags, 0) == false, i.e. the ped fails 140437210 (dead or flagged states); scripts compare (list, 1024) with < 3 and > 0; sorts after 0x6E37"
}
```
