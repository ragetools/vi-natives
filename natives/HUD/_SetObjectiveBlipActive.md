---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_OBJECTIVE_BLIP_ACTIVE

```c
// 0x08D576189DCC9F68
BOOL _SET_OBJECTIVE_BLIP_ACTIVE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C3790",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "HUD::_SET_OBJECTIVE_BLIP_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, bool) -> bool: FUN_1444edd50 finds the object by id in manager FUN_140a54d90 (type 0x10) and calls FUN_1429e9e60(.., bool); scripts call it with the result of BLIP_ADD_FOR_ENTITY and 0; noun a guess"
}
```
