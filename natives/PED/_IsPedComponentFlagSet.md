---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_COMPONENT_FLAG_SET

```c
// 0xCC532654BF7AE433
BOOL _IS_PED_COMPONENT_FLAG_SET(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8C080",
 "calls": 32,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_COMPONENT_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: ped ECS component 0x12 (144e59150) +0x3c bit 0 (144ef62d0 with flag 0); scripts test it beside IS_PED_DEAD_OR_DYING on entities from items; meaning unread"
}
```
