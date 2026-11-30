---
ns: PLAYER
aliases: ["_RESET_PLAYER_ACTION_PROGRESS"]
confidence: rage.tools estimate low
---
## _RESET_INTERACTION_PROGRESS

```c
// 0x9D88EF5E0845B08C
void _RESET_INTERACTION_PROGRESS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD450",
 "calls": 31,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_INTERACTION_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction): queues {handle, command 0xAC4E72FE, 1} on library +0x6F90; always paired with 0xBF64 on the same interaction before _SET_INTERACTION_LABEL sets new text; command unresolved"
}
```
