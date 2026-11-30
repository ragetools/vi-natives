---
ns: PLAYER
aliases: ["_RESET_PLAYER_ACTION_STATE"]
confidence: rage.tools estimate low
---
## _CLEAR_INTERACTION_STATE

```c
// 0xBF64780B15DB456B
void _CLEAR_INTERACTION_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD4A0",
 "calls": 55,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_INTERACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14451b910 resolves the class-0xD5CBB7E8 interaction and queues command (0xE87CE88B, 1) in library +0x6F90; scripts call it with 0x9D88 before _SET_INTERACTION_LABEL/_PRESET re-sets the same interaction; exact state guessed"
}
```
