---
ns: STREAMING
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_FLAG_A

```c
// 0x92EB55352A36EB37
void _CLEAR_HANDOFF_FLAG_A();
```

## Research
```json
{
 "rva": "0x0445CBB0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HANDOFF_FLAG_A",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): when a player switch is in progress (1451ed070 is the IS_PLAYER_SWITCH_IN_PROGRESS core) and 0x1476d4a88 is set, clears bit 0x100 of the switch flags 0x1476d4a90 (14265be80); \"handoff\" is the model's word for the switch, and what the flag means is open"
}
```
