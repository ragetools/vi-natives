---
ns: PLAYER
confidence: rage.tools estimate low
---
## _COMMIT_PLAYER_GROUP

```c
// 0xD918A29DFF970F1C
void _COMMIT_PLAYER_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD360",
 "calls": 45,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_COMMIT_PLAYER_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player action group -> queues (group, command 0xBF8732D7, 1) at library +0x7430 (FUN_1436d9300); called right after a group is built and again with 0xF93F/0x6AF9 before it is freed; command hash not resolved"
}
```
