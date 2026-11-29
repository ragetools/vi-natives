---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CLEAR_HALT_ALT_PLAYER_SWITCH_STAGE

```c
// 0x05E8F916B13E5B9F
void _CLEAR_HALT_ALT_PLAYER_SWITCH_STAGE();
```

## Research
```json
{
 "rva": "0x0445CB30",
 "calls": 19,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CLEAR_HALT_ALT_PLAYER_SWITCH_STAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: if IS_PLAYER_SWITCH_IN_PROGRESS (1451ed070) and the switch-type-4 manager is active (byte 1476d4c38) clears bit 4 of its flags 1476d4c40 (14265d070); one of 7 handlers clearing switch flags (the pattern of V's ALLOW_PLAYER_SWITCH_*) but these lie between CLEAR_FOCUS and CLEAR_HD_AREA, so the word is invented"
}
```
