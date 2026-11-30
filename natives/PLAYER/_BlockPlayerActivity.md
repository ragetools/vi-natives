---
ns: PLAYER
aliases: ["SET_DISABLE_PLAYER_AUTO_VAULT"]
confidence: rage.tools estimate low
---
## _BLOCK_PLAYER_ACTIVITY

```c
// 0xCB97AF87361838B0
void _BLOCK_PLAYER_ACTIVITY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FCBA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_BLOCK_PLAYER_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(int mask): player manager DAT_14a94b7a8 +0x178 |= mask; 0xC0A47B91 (estimated UNREGISTER_PLAYER_ACTIVITY, sorts in the U region) clears the same bits, so BLOCK/UNBLOCK pair assumed; script passes 2048 once; bit meaning unknown"
}
```
