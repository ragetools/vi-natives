---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_ENTITY_RADIO_IS_ON

```c
// 0x2D6C7D8A73506B74
BOOL _GET_ENTITY_RADIO_IS_ON(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF3FF0",
 "calls": 45,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_ENTITY_RADIO_IS_ON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1458cbd30: entity audio object (141be5130: vehicle/ped/object audio) byte +0x3d7; arg1 true returns the flag alone, false also requires vfunc+0x68; called beside 3834 (entity radio station) in the same scripts; which flag +0x3d7 is remains a guess"
}
```
