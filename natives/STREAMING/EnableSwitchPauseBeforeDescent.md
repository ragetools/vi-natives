---
ns: STREAMING
aliases: ["_FADE_IN_PLAYER_SWITCH"]
confidence: rage.tools exe-ghidra-official
---
## ENABLE_SWITCH_PAUSE_BEFORE_DESCENT

```c
// 0x634900612E798E5C
void ENABLE_SWITCH_PAUSE_BEFORE_DESCENT();
```

## Research
```json
{
 "rva": "0x0445D5B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "(): when a player switch is in progress (same checks as IS_SWITCH_READY_FOR_DESCENT) and the long-range switch flag 1476d4a88 is set, ORs 0x40 into the switch flags; called right after SET_PLAYER_SWITCH_OUTRO; official GTA V name, void() fits",
 "estimate": "STREAMING::_FADE_IN_PLAYER_SWITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): when a player switch is in progress and 0x1476d4a88 is set, ORs 0x40 into the switch flags 0x1476d4a90 (14265c1b0); the setter side of the _CLEAR_HANDOFF_FLAG_ group; FADE_IN comes from the model, the order only"
}
```
