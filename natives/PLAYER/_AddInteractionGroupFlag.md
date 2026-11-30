---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _ADD_INTERACTION_GROUP_FLAG

```c
// 0xCD4EDA6803090AFB
void _ADD_INTERACTION_GROUP_FLAG(int group, Hash flag);
```

## Parameters
* **group**:
* **flag**:

## Research
```json
{
 "rva": "0x044FBF20",
 "calls": 3468,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves the interaction group, validates the hash in table 0x148efdb28 and queues it on 0x14a9b3e18+0x72A0; 3468 calls, always on the id returned by _REGISTER_INTERACTION_GROUP right after registration.",
 "estimate": "PLAYER::_ADD_INTERACTION_GROUP_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, hash): class 0x6FB75677 group, hash validated in DAT_148efdb28 (FUN_140c87010) and queued on DAT_14a9b3e18+0x72A0 (FUN_1436d8d20); 3468 calls right after 0x4C941FA2C85614FE (_REGISTER_INTERACTION_GROUP); renamed to the shipped group noun, sorts after 9164 and before the child adders; flag still a guess"
}
```
