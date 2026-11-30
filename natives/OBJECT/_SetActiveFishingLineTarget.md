---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_ACTIVE_FISHING_LINE_TARGET

```c
// 0x13BA7A0C119878CD
void _SET_ACTIVE_FISHING_LINE_TARGET(Entity p0, Entity p1, float p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A8DBF0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_ACTIVE_FISHING_LINE_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "(rod or ped, entity, float, float) -> 144a98e00 (object or the ped's weapon object), weapon component 14523f870 and the fishing-rod extension shared with _SET_FISHING_BAIT; one shared.story000 call"
}
```
