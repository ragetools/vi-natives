---
ns: PLAYER
aliases: ["_DEACTIVATE_INTERACTION_GROUP"]
confidence: rage.tools estimate low
---
## _CLOSE_INTERACTION_GROUP

```c
// 0xF93FE5615A3D1926
void _CLOSE_INTERACTION_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD2C0",
 "calls": 125,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLOSE_INTERACTION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction group): class CPlayerActionGroup (joaat 0x6FB75677) handle -> queues command 0x13BA15E8 on library +0x7430; almost always followed by _UNREGISTER_INTERACTION_GROUP and the handle zeroed; command unresolved"
}
```
