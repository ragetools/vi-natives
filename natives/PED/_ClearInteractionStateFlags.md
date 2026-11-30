---
ns: PED
aliases: ["_CLEAR_INVENTORY_FLAGS_FOR_PED"]
confidence: rage.tools estimate low
---
## _CLEAR_INTERACTION_STATE_FLAGS

```c
// 0x1C20467F01ED5D89
void _CLEAR_INTERACTION_STATE_FLAGS(Ped p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A7FA80",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_INTERACTION_STATE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "On the ped component (same getter as 0xEFD6) first bool clears bit 1 of +0x10, second clears bits 2 and 3, each with a change callback, then resets handles +0xcd0/+0xd30 and bit 21 of +0x14; called (PLAYER_PED_ID,1,1)."
}
```
