---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_MODIFIER_FROM_PED

```c
// 0x8D7996B61B2A921B
void _REMOVE_MODIFIER_FROM_PED(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3FC0",
 "calls": 308,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_MODIFIER_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash): FUN_144be5a20 -> FUN_1436001f0 removes the hash from the capped list +0x1638/+0x163c of component FUN_144fa1860 and unapplies its definition (table DAT_14a9e8908+0x500, FUN_143600060); add twin 5002 (FUN_140cb4c50 appends). New: two literals resolve through the text table, 0xAFD53E15 \"relaxed\" and 0xFCA8B763 \"excited\", so the hashes are emotional states; the 99-use 0xE"
}
```
