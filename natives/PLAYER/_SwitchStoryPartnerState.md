---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SWITCH_STORY_PARTNER_STATE

```c
// 0xC6BE24CDE9C138D4
void _SWITCH_STORY_PARTNER_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04509490",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SWITCH_STORY_PARTNER_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int 1..4) -> thunk_FUN_14332fc00: maps 1/2/3/4 to 1/3/4/2 and pushes it into the lock-free queue at 0x148568a78 (FUN_14332fc60); the story script picks the value from a four-way switch beside _GET_PARTNER_PLAYER_CHARACTER_HASH with hashes 0x3A849CD1/0x7406E19A/0xAECF92C0/0x669E422C; consumer unknown"
}
```
