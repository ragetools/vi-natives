---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _SET_STORY_CHARACTER_TEMPERAMENT_STATE

```c
// 0x87AEEACD9CD27646
void _SET_STORY_CHARACTER_TEMPERAMENT_STATE(Hash character, Hash state);
```

## Parameters
* **character**:
* **state**:

## Research
```json
{
 "rva": "0x04508CB0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "story-character record (the lookup GET_TIME_SINCE_LAST_DEATH and the temperament getters share) +0x140 = hash; called for lucia with 0x6589F4EB/0x62D5B4D9 behind a 'temperament' tunable; sits between TEMPERAMENT_CONDITION and _VALUE",
 "estimate": "PLAYER::_SET_STORY_CHARACTER_TEMPERAMENT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, hash) -> FUN_14450fbc0: player-manager record +0x140 = hash; called for lucia with 0x6589F4EB or 0x62D5B4D9 behind tunable and flag checks, and for both characters elsewhere; hashes unresolved, so STATE is a placeholder that sorts between 0xB99B and 0x7EC2"
}
```
