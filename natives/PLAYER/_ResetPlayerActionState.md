---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_PLAYER_ACTION_STATE

```c
// 0xBF64780B15DB456B
void _RESET_PLAYER_ACTION_STATE(int p0);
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
 "estimate": "PLAYER::_RESET_PLAYER_ACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player action -> queues (action, command 0xE87CE88B, 1) at library +0x6F90; called after 0x9D88 on the same action; command hash not resolved"
}
```
