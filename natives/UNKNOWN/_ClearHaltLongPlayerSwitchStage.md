---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CLEAR_HALT_LONG_PLAYER_SWITCH_STAGE

```c
// 0xD0C1413D14AC9171
void _CLEAR_HALT_LONG_PLAYER_SWITCH_STAGE();
```

## Research
```json
{
 "rva": "0x0445CB70",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CLEAR_HALT_LONG_PLAYER_SWITCH_STAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: if switch in progress and the long-switch manager is active (1476d4a88) clears bit 0x40 of 1476d4a90 (14265c220 -> 14265be80); neighbours clear 0x100/0x80/0x20 there, matching V's four ALLOW_PLAYER_SWITCH_* pause-before flags; called when GET_PLAYER_SWITCH_STATE==11; word invented"
}
```
