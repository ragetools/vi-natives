---
ns: TASK
confidence: rage.tools estimate low
---
## _HAS_SOCIAL_INTERACTION_OPTION

```c
// 0x1D6795A831C2BBC8
BOOL _HAS_SOCIAL_INTERACTION_OPTION(Entity p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BF9C0",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "TASK::_HAS_SOCIAL_INTERACTION_OPTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4a00(ped, ped, mode) -> bool: mode 3 FUN_1436c4110, mode 2 FUN_1436c41a0, mode 1 FUN_1436c4310 (the check 0x4FC2 makes before giving its task); the tests read ped component FUN_144ef6280 and the other ped's FUN_144e23bb0 +0x10 bits; scripts call it after GET_PLAYER_INTERACTION_TARGET_ENTITY with mode 1; sorts before 0xB178 and HAS_STREAMED_TXD_LOADED"
}
```
