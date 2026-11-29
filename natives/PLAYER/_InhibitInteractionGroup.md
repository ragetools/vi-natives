---
ns: PLAYER
confidence: rage.tools estimate low
---
## _INHIBIT_INTERACTION_GROUP

```c
// 0xE8BB5A4A12A329E1
void _INHIBIT_INTERACTION_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502980",
 "calls": 63,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_INHIBIT_INTERACTION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group): FUN_1420f4ac0 resolves class 0x6FB75677 and sets bit 4 (|0x10) of group flags +0x148; counterpart of 0xD3A9; sits between 0x9D69 _INCLUDE_INTERACTION and 0x5960 _INHIBIT_INTERACTION as the set-group member of that family"
}
```
