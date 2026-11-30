---
ns: PLAYER
aliases: ["_GET_SCRIPTED_REQUEST_STATUS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_SCRIPTED_INTERACTION_COOLDOWN_STATE

```c
// 0xDAE6089FC1D93D22
int _GET_SCRIPTED_INTERACTION_COOLDOWN_STATE(Hash interaction);
```

## Parameters
* **interaction**:

## Return value

## Research
```json
{
 "rva": "0x04501CF0",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Binary search by hash; returns 2 if not found, 1 if blocked or still within a game-time cooldown, else 0. Scripts treat 1 or 2 as unavailable. | third blind reading agrees: _GET_SCRIPTED_INTERACTION_COOLDOWN_STATE"
}
```
