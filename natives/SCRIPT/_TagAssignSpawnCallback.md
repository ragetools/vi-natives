---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_ASSIGN_SPAWN_CALLBACK

```c
// 0x925DAE1ED40BB5A1
void _TAG_ASSIGN_SPAWN_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04465D30",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_ASSIGN_SPAWN_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate) -> 141b760a0 stores a second callback on the script record; the callback receives a tag record and switches on f_10 = 0x041F8F66 perschar / 0x34D90761 ped, then tasks that ped (_TAG_GET_PERSCHAR_INDEX, _TAG_GET_PED); called right after 0x272F"
}
```
