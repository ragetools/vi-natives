---
ns: WEAPON
confidence: rage.tools estimate low
---
## _CLEAR_INVENTORY_FLAGS_FOR_PED

```c
// 0x1C20467F01ED5D89
void _CLEAR_INVENTORY_FLAGS_FOR_PED(Entity p0, BOOL p1, BOOL p2);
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
 "estimate": "WEAPON::_CLEAR_INVENTORY_FLAGS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool, bool) -> weapon component 14520f7a0 -> 142db0610: first bool clears flag bit1 of +0x10, second clears bits 2 and 3, each with a change notification, then 142da41e0; called (player,1,1) after zeroing a stored 16-byte weapon guid and beside 0x99C31C733F25BFC5/0x1782B2A3176DB5F1"
}
```
