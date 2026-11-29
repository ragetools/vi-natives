---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_TRACK_MODEL_INSTANCES

```c
// 0x2182A6CDBAE7E971
void _SET_TRACK_MODEL_INSTANCES(Any p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16670",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_TRACK_MODEL_INSTANCES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit model hash 0x0AD2A2C2F269401C, BOOL) -> 143c23500: for every entity listed for the model in DAT_14a024230 that has component DAT_14999b360, BOOL adds component DAT_14999b2ec when missing (1420aa9f0) or removes it (145248740); billionairefun turns it on within 500 m; component meaning unknown"
}
```
