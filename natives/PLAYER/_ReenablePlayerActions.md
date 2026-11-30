---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REENABLE_PLAYER_ACTIONS

```c
// 0xB448D91A495F1B5F
void _REENABLE_PLAYER_ACTIONS();
```

## Research
```json
{
 "rva": "0x04504900",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_REENABLE_PLAYER_ACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144514840 zeroes byte 0x149e24f51, the mask a disable-actions native ORs bits into; clubdeal calls it in cleanup after _CLEAR_PLAYER_INTERACTIVE_FOCUS and resetting ped config flags."
}
```
