---
ns: PLAYER
aliases: ["_GET_PLAYER_CHOICE_BY_VERB"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PLAYER_GROUP_OPTION_BY_VERB

```c
// 0xBBCCC7479BF59946
int _GET_PLAYER_GROUP_OPTION_BY_VERB(int group, Hash verb);
```

## Parameters
* **group**:
* **verb**:

## Return value

## Research
```json
{
 "rva": "0x04500F10",
 "calls": 949,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "same as 0xE6BEECFB but matches the child's second hash +0x448 (nonzero required) instead of its name; returns child handle +0x248; scripts use it as fallback when a cached handle is 0",
 "estimate": "PLAYER::_GET_PLAYER_CHOICE_BY_VERB",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: as 0xE6BEECFB but matches the child's verb hash +0x448 (\"taunt\", \"accept\", \"give\", \"help\"); BY_NAME < BY_VERB < FROM_INDEX keeps address order; noun unsettled"
}
```
