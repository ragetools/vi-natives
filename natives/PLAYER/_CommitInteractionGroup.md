---
ns: PLAYER
aliases: ["_COMMIT_PLAYER_GROUP"]
confidence: rage.tools estimate low
---
## _COMMIT_INTERACTION_GROUP

```c
// 0xD918A29DFF970F1C
void _COMMIT_INTERACTION_GROUP(int p0);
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
 "estimate": "PLAYER::_COMMIT_INTERACTION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction group): queues command 0xBF8732D7 on library +0x7430; called right after a group is built and its flags added, and again with 0xF93F/0x6AF9 before it is unregistered; command unresolved"
}
```
