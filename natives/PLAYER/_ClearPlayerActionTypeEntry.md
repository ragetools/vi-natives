---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_ACTION_TYPE_ENTRY

```c
// 0x110A18B434463D0D
void _CLEAR_PLAYER_ACTION_TYPE_ENTRY(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD040",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_ACTION_TYPE_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> FUN_1436d7440 removes the hash from the player-action library DAT_14a9b3e18 map +0x7C98 (count +0x7CA8); 0xF4450B5400C2BB2D adds the same hashes (0x705A67CF, 0x86466347; the latter is also a verb passed to 0xA484B343073ABC02); what the entry does is unknown"
}
```
