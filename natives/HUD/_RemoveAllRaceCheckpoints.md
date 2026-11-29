---
ns: HUD
confidence: rage.tools estimate low
---
## _REMOVE_ALL_RACE_CHECKPOINTS

```c
// 0x4D28C916FF0C513B
BOOL _REMOVE_ALL_RACE_CHECKPOINTS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C10930",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_REMOVE_ALL_RACE_CHECKPOINTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot 1..4) -> bool: 142d0f6c0() then 142d0f610(slot) on the manager F328 writes (DAT_149aa53b0); callers clear slots 2,3,4 in vehicleracing/stuntpromotertrials/dronerace; noun is a guess; must sort before REMOVE_ALL_SHOCKING_EVENTS_OF_TYPE"
}
```
