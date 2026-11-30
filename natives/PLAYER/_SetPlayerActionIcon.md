---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_ICON

```c
// 0xD05CADA973CF184D
void _SET_PLAYER_ACTION_ICON(int p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045071A0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_ICON",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445119c0 resolves the class-0xD5CBB7E8 action (FUN_1409e4c30) and, for a nonzero hash, queues command vtable 0x146625bd0 {hash, 2}; scripts pass 0xE2E8B6DD/0x35F799B4 as the last setup call on an interaction; noun a guess"
}
```
