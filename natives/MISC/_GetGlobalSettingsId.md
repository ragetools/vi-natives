---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_ID

```c
// 0xD55730B001DAFE90
int _GET_GLOBAL_SETTINGS_ID();
```

## Return value

## Research
```json
{
 "rva": "0x044FF6F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: FUN_145925fc0 returns +0x18 of the struct at *DAT_149e25720 (its +0x0 / +0x4 / +0x8 / +0xC are what 0xECFE, GET_LOCAL_PLAYER_GAMEPAD_AIM_STATE, 0x9914 and GET_LOCAL_PLAYER_AIM_STATE return); shared passes the id to 0x1D3E605C8C266E8F (TUNABLE_TRY_GET_INT estimate); what the id names is open"
}
```
