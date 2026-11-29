---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_PLAYER_ACTION_PROGRESS

```c
// 0x9D88EF5E0845B08C
void _RESET_PLAYER_ACTION_PROGRESS(int p0);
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
 "estimate": "PLAYER::_RESET_PLAYER_ACTION_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player action -> queues (action, command 0xAC4E72FE, 1) at library +0x6F90 (FUN_1436d9000); always paired with 0xBF64 on the same action before its text/state is set again (0xDA932CAEE92F54FB, 0x6377BDA09140EF83); command hash not resolved"
}
```
