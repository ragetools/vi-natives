---
ns: PLAYER
aliases: ["_CLOSE_PLAYER_GROUP"]
confidence: rage.tools estimate low
---
## _COMMIT_INTERACTION_GROUP_CHOICES

```c
// 0x6AF9F7BD3763C8DE
void _COMMIT_INTERACTION_GROUP_CHOICES(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD310",
 "calls": 49,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_COMMIT_INTERACTION_GROUP_CHOICES",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction group): queues command 0xBC9641FE on library +0x7430; called with 0xD918/0xF93F right before _UNREGISTER_INTERACTION_GROUP, once over an array of groups; command unresolved, verb guessed"
}
```
