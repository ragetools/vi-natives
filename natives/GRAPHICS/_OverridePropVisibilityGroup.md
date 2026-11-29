---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _OVERRIDE_PROP_VISIBILITY_GROUP

```c
// 0x7CCAEC052B6D8675
void _OVERRIDE_PROP_VISIBILITY_GROUP(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C0F9D0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_OVERRIDE_PROP_VISIBILITY_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, BOOL): thunk 1457d93e0 -> 141616bc0 group index -> 1418e30f0 writes byte +0x2c of the 0x30-byte record in DAT_147528990 and recurses over its children; set/cleared in pairs by club and finale scripts (0x13A72581, 0x0AC30453, 0x765EA8BA); sorts after the item form 0xB8D9"
}
```
