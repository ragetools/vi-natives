---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _REQUEST_INTERACTION_GROUP_REMOVE_OPTION

```c
// 0x3F46B351D9994B21
void _REQUEST_INTERACTION_GROUP_REMOVE_OPTION(int group, Hash option);
```

## Parameters
* **group**:
* **option**:

## Research
```json
{
 "rva": "0x04505820",
 "calls": 33,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_144513150 walks the group's child interactions (+0xFC/+0x100) and detaches the one whose +0x24 equals the hash; scripts call it before _UNREGISTER_STANDALONE_INTERACTION and re-adding the option.",
 "estimate": "PLAYER::_REQUEST_INTERACTION_GROUP_REMOVE_OPTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group, option name hash): FUN_1436d1430 walks the group's children (+0xFC/+0x100, pool DAT_14a9b3f48), finds the one whose +0x24 equals the hash, detaches it (FUN_1436d0850), releases its handle +0x248 when group bit 0 is set and returns it to the library; literals 0xFA7CD27F/0x7C4E820A are the child names _GET_PLAYER_CHOICE_BY_NAME looks up; the removal is certain, th"
}
```
