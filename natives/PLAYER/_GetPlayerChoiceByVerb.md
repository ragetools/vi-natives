---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHOICE_BY_VERB

```c
// 0xBBCCC7479BF59946
int _GET_PLAYER_CHOICE_BY_VERB(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04500F10",
 "calls": 949,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CHOICE_BY_VERB",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: as 0xE6BEECFB but matches the child's verb hash +0x448 (\"taunt\", \"accept\", \"give\", \"help\"); BY_NAME < BY_VERB < FROM_INDEX keeps address order; noun unsettled"
}
```
