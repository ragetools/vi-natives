---
ns: MISC
confidence: rage.tools estimate low
---
## _REGISTER_TAGGED_AREA_ALLOWANCE_FOR_PED

```c
// 0x73AF5F856B551240
void _REGISTER_TAGGED_AREA_ALLOWANCE_FOR_PED(int p0, Entity p1, float p2, int p3, float p4, float p5, float p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03C1A2C0",
 "calls": 637,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "MISC::_REGISTER_TAGGED_AREA_ALLOWANCE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: renamed for order (see 3416; group < entity variant forces a word after GROUP); code unchanged: same manager, entity list +8/+0x10; scripts pass PLAYER_PED_ID; removed by 0x52A5/0x7BC0"
}
```
