---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_GESTURE_GROUP

```c
// 0x62B93B18D3732493
void _SET_PED_GESTURE_GROUP(Entity p0, Any p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C3990",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_GESTURE_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, 64-bit hash, bool, bool) -> FUN_1444edab0: ped component FUN_141655380 takes the hash and two bools; scripts call it after SET_PED_CAN_PLAY_GESTURE_ANIMS with 0x96B480C15DDE0CA1; noun a guess"
}
```
