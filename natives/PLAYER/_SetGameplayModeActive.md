---
ns: PLAYER
aliases: ["_SET_INTOXICATION_POSTFX_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_GAMEPLAY_MODE_ACTIVE

```c
// 0x76399274BA3EB397
void _SET_GAMEPLAY_MODE_ACTIVE(int p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C34B0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_GAMEPLAY_MODE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444ee250: index 0..3 picks flag byte DAT_149e24bc4/bc5/bc6 (index 3 also FUN_1433323d0(2,..)) and broadcasts on bus DAT_149e24ba0; shared.cs sets 1/0 beside ANIMPOSTFX stop; noun a guess"
}
```
