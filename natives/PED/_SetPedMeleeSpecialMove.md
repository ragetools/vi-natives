---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MELEE_SPECIAL_MOVE

```c
// 0x68915BF02FAFDE5E
void _SET_PED_MELEE_SPECIAL_MOVE(Entity p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD9D10",
 "calls": 58,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MELEE_SPECIAL_MOVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash,flags): FUN_1437b01b0(ped,&hash,&(flags&0x1b|4)); scripts pass hashes 0x8DFCA6E0, 0x52E52270 with 18 or 0 on the player; in the melee run after 0xD97D; meaning guessed"
}
```
