---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_INTERACTION_BIT_3

```c
// 0xEDDAD55304277265
void _SET_INTERACTION_BIT_3(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045063A0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_INTERACTION_BIT_3",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (action) -> FUN_144512930: CPlayerAction (FUN_1409e4c30, class 0xD5CBB7E8) flags +0x8c |= 8, one way; set right after an action is added (0xA484B343073ABC02) unless a script option bit is set; meaning of the bit unknown"
}
```
