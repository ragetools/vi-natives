---
ns: PLAYER
confidence: rage.tools estimate low
---
## _HOLD_INTERACTION_CLEAR

```c
// 0xD54B365970D5FA20
void _HOLD_INTERACTION_CLEAR(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045027F0",
 "calls": 98,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_HOLD_INTERACTION_CLEAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle): FUN_145e53e30 resolves class 0xD5CBB7E8 (FUN_1409e4c30) and clears bit 2 (&0xFB) of +0x8C; counterpart of 0x5CFF (_HOLD_INTERACTION, sets it) just after; scripts clear bits 1 and 2 together (with 0x1E21) when the player enters a volume and set both (0xE269 + 0x5CFF) when he leaves; sorts before HOLD_INTERACTION by the underscore rule; family verbs are invented"
}
```
