---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SECTION_FLAG_OF_COMPOUND

```c
// 0xBA025254EF860BBA
void _SET_SECTION_FLAG_OF_COMPOUND(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C16070",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_SECTION_FLAG_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, bit 0..4, BOOL): thunk_FUN_142afa6e0 -> FUN_142afa5f0 record, sets/clears bit of its first bitset; compound helpers of the 142afa000 family; bracket SET_SCRIPT_GFX_DRAW_ORDER.._SET_STATE_FLAG_OF_COMPOUND; noun a guess"
}
```
