---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_STORY_CHARACTER_TEMPERAMENT_STATE

```c
// 0x87AEEACD9CD27646
void _SET_STORY_CHARACTER_TEMPERAMENT_STATE(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508CB0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_STORY_CHARACTER_TEMPERAMENT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, hash) -> FUN_14450fbc0: player-manager record +0x140 = hash; called for lucia with 0x6589F4EB or 0x62D5B4D9 behind tunable and flag checks, and for both characters elsewhere; hashes unresolved, so STATE is a placeholder that sorts between 0xB99B and 0x7EC2"
}
```
