---
ns: STREAMING
confidence: rage.tools estimate low
---
## _FADE_IN_PLAYER_SWITCH

```c
// 0x634900612E798E5C
void _FADE_IN_PLAYER_SWITCH();
```

## Research
```json
{
 "rva": "0x0445D5B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_FADE_IN_PLAYER_SWITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): when a player switch is in progress and 0x1476d4a88 is set, ORs 0x40 into the switch flags 0x1476d4a90 (14265c1b0); the setter side of the _CLEAR_HANDOFF_FLAG_ group; FADE_IN comes from the model, the order only"
}
```
