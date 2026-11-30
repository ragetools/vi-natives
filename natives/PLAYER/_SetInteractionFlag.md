---
ns: PLAYER
aliases: ["_SET_INTERACTION_BIT_3"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_INTERACTION_FLAG

```c
// 0xEDDAD55304277265
void _SET_INTERACTION_FLAG(int interaction);
```

## Parameters
* **interaction**:

## Research
```json
{
 "rva": "0x045063A0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction): CPlayerAction handle (class 0xD5CBB7E8) byte +0x8C |= 0x08, the inverse of _CLEAR_PLAYER_ACTION_FLAG; scripts call it after _ADD_INTERACTION_OPTION_FLAG and before _REGISTER_INTERACTION_ON_TRIGGERED, or instead of the clear",
 "estimate": "PLAYER::_SET_INTERACTION_BIT_3",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (action) -> FUN_144512930: CPlayerAction (FUN_1409e4c30, class 0xD5CBB7E8) flags +0x8c |= 8, one way; set right after an action is added (0xA484B343073ABC02) unless a script option bit is set; meaning of the bit unknown"
}
```
