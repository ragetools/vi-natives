---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IS_SETTING_ENABLED_1

```c
// 0x4D0BFDB9EB2EF3F4
BOOL _GET_IS_SETTING_ENABLED_1();
```

## Return value

## Research
```json
{
 "rva": "0x044BEA00",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_SETTING_ENABLED_1",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6040: user settings byte +0x384 AND master +0x37c (0x142630B5's byte); gamemodes returns early when false; first of a run of seven setting getters (+0x384, +0x37b, +0x37f, +0x382, +0x380, +0x37c, +0x376) between GET_IS_PED_AIMING_IN_THE_AIR and GET_IS_TASK_ACTIVE, numbered in handler order"
}
```
