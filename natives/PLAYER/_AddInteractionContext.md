---
ns: PLAYER
aliases: ["_ADD_INTERACTION_GROUP_CONTEXT"]
confidence: rage.tools estimate low
---
## _ADD_INTERACTION_CONTEXT

```c
// 0x916477ADD9DAFE41
void _ADD_INTERACTION_CONTEXT(int p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FBDD0",
 "calls": 237,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_INTERACTION_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the interaction group (SharedBy33_GetPlayerGroup), validates the hash in table 0x148efdb40 and appends (group handle, hash) to the interaction manager 0x14a9b3e18 queue +0x7740; scripts call it on a group right after 0xCD4E flags."
}
```
