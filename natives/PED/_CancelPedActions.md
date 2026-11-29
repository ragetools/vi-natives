---
ns: PED
confidence: rage.tools estimate low
---
## _CANCEL_PED_ACTIONS

```c
// 0xEFD6DB54B79843AA
void _CANCEL_PED_ACTIONS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7F7B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CANCEL_PED_ACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): component 14520f7a0 (ECS kind 0x60000) -> 142daf6b0 resets its +0x1470/+0x14c0 sets and +0xd90 state and releases +0x1518; one call; sorts after 0xD7FA, before 0xCB47 (CANCEL after CAN_)"
}
```
