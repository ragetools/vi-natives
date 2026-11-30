---
ns: MISC
aliases: ["GET_HEALTH_DATA"]
confidence: rage.tools estimate low
---
## _GET_GAME_STATE_HASHES

```c
// 0x3DD1902544B361DE
void _GET_GAME_STATE_HASHES(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0ADA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_GET_GAME_STATE_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "145c07ef0: appends every key (dword +0x10 of 0x28-byte entries) of the hash set at singleton 0x14aae3b70 +0x30/+0x38 to the script array; shared.cs passes a new HashString[] and iterates it."
}
```
