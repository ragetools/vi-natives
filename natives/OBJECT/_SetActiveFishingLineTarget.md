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
 "estimate_evidence": "confidence:low: (rod entity or ped, entity, float, float) -> 144a98e00 (object, or a ped's weapon object), weapon component 14523f870, extension 0xF8C4FCF4 (the fishing-rod extension of _SET_FISHING_ROD_FLAGS), 142553e40 stores the second entity at +0x88 with the floats; fishing script (FISHING_BAIT); must sort below SET_AIRCRAFT_; the model's estimate"
}
```
