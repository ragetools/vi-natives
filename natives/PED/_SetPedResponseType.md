---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_RESPONSE_TYPE

```c
// 0x575318448FBD32EA
void _SET_PED_RESPONSE_TYPE(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDA630",
 "calls": 1052,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_RESPONSE_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, type<14, value): FUN_142144540 ensures component 0x2003b; FUN_14121bb50 stores value at +0x140 and moves the state +0x158 to type with a transition (FUN_14121be30); GTA V SET_PED_RESET_FLAG sorts here but is a per-frame bool flag, not a 14-state machine; unsettled"
}
```
