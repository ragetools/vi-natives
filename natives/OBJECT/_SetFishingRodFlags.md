---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_FISHING_ROD_FLAGS

```c
// 0x0F456975F69039B3
void _SET_FISHING_ROD_FLAGS(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8F610",
 "calls": 41,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_FISHING_ROD_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, mask, bool) -> object, or a ped's current weapon object (144310e90, ped +0x1410), extension 0xF8C4FCF4 found in list +0x754/+0x758 of comp 0x8001d +0x1f08; sets/clears mask bits 0..11 of +0x2c; callers shared.story000 + hightechfishing with particle fx and blackboard hashes; sorts after SET_FISHING_BAIT; the fishing reading rests on the callers only"
}
```
