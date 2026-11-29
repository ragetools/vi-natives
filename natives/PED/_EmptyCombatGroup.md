---
ns: PED
confidence: rage.tools estimate low
---
## _EMPTY_COMBAT_GROUP

```c
// 0xCCD4E15ECC8E3A8D
void _EMPTY_COMBAT_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD0370",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_EMPTY_COMBAT_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash): FUN_140a0f4b0 finds the combat group in map 0x149e40c58 (the one _CREATE_COMBAT_GROUP registers) and calls FUN_141511bd0(member, 0xB) on each member of list +0xd8, the detach _CLEAR_PED_COMBAT_GROUP does with reason 0xC; scripts follow it with 0xACB7F5570B7A3CA0 (removes the group)"
}
```
