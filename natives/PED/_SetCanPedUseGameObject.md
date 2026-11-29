---
ns: PED
confidence: rage.tools estimate low
---
## _SET_CAN_PED_USE_GAME_OBJECT

```c
// 0xCFFBC2925714DF35
void _SET_CAN_PED_USE_GAME_OBJECT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E920",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_CAN_PED_USE_GAME_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> ped component 0x20043 (14520f7a0, the sports component): bit 11 of +0x14 set (only if bit 6 of +0x13 is set) or cleared, notification 0x2b; clubdeal calls it with 1 beside anim-scene checks; words guessed"
}
```
