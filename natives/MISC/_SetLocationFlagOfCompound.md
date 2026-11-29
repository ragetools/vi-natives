---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_LOCATION_FLAG_OF_COMPOUND

```c
// 0xA07CFB5742F38176
void _SET_LOCATION_FLAG_OF_COMPOUND(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C15880",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_LOCATION_FLAG_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, flag, BOOL): thunk_FUN_142afa960 sets/clears bit flag of the bitset +0x20 of the compound record (142af9690) and for flags 1..5 also sets location-table flag 12/14/13/15/2 (FUN_142afa5e0, DAT_149e25070); sibling of shipped _SET_STATE_FLAG_OF_COMPOUND; must sort before _SET_MATERIAL_FILL_LEVEL_FOR_ENTITY"
}
```
