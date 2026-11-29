---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _TALLY_GET_COLLECTABLES_IN_GROUP

```c
// 0x526951D18539A63F
void _TALLY_GET_COLLECTABLES_IN_GROUP(unsigned int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468930",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "COLLECTABLE::_TALLY_GET_COLLECTABLES_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, out int array); 14446d760: game data DAT_14a922f98 vf40/vfA8 record, sorted map +0x2c8/+0x2d0 by hash (143307f40), copies the record's hash array (+0x10, count +0x18) into the script array; story000 iterates the result with _COLLECTABLE_GET_NUM_FOUND for groups 0x178A2D97/0xF6401A74/...; the word TALLY is invented to sort between the TAG block and TERMINATE_THREAD (STO"
}
```
