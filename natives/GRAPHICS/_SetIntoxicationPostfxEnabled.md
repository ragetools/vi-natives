---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_INTOXICATION_POSTFX_ENABLED

```c
// 0x76399274BA3EB397
void _SET_INTOXICATION_POSTFX_ENABLED(int p0, BOOL p1, BOOL p2);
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
 "estimate": "GRAPHICS::_SET_INTOXICATION_POSTFX_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index 0..3, bool, bool) -> FUN_1444ee250: index 3 also calls FUN_1433323d0(2, ..), then the bool goes to DAT_149e24bc4/bc5/bc6 and is broadcast on bus DAT_149e24ba0 (FUN_1458fb060); scripts toggle it beside _ANIMPOSTFX_STOP_STACKHASH_POSTFX and a ped blackboard bool; noun a guess"
}
```
