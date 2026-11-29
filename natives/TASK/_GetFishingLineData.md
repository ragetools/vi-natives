---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_FISHING_LINE_DATA

```c
// 0xE0F77EF5F108143D
BOOL _GET_FISHING_LINE_DATA(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A830F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_GET_FISHING_LINE_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (rod entity, &struct{3 floats}) -> bool: 144ab2530 takes the object or a ped's held weapon with weapon tag 0x9C (fishing rod), component 144eaa5a0 entry 0xF8C4FCF4 (+0x754/+0x758), 142553d20 writes {linked entity +0xA0, rod +0xA0, max(0,f)}; shared.story000 tests x > y-0.1 beside TASK._GET_HOLD_TO_REEL_SETTING_ENABLED; the noun LINE is a guess"
}
```
