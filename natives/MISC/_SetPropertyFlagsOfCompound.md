---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_PROPERTY_FLAGS_OF_COMPOUND

```c
// 0x3DC7ED18A4717EB2
void _SET_PROPERTY_FLAGS_OF_COMPOUND(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15E20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_PROPERTY_FLAGS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, BOOL) -> thunk 142afb280: compound get-or-create 142afa5f0 (record table DAT_147bd1c80), writes +0x60 = -BOOL (all bits on/off); neighbour 0x1BBE (3c15dd0, 142afb230) ORs one bit 1<<n into the same +0x60 and scripts call 1BBE(p,n) when n>=0 else 3DC7(p,1), and 3DC7(p,0) in cleanup; bit test 142afb250 has no native; noun of the bitset unknown, word chosen to sort in "
}
```
