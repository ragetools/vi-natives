---
ns: OBJECT
confidence: rage.tools estimate low
---
## _RESET_DOOR_STATE

```c
// 0x3B63083E829E8335
void _RESET_DOOR_STATE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD61C0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_RESET_DOOR_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id) -> void: door entity component (142c13020) -> 143ae67c0(+0x40, +0x50) re-applies the stored state; cleanup sites call it right after 0xA2A6(door); sorts after it and before _RESET_GAMEPLAY_CAM_HEADING_AND_PITCH"
}
```
