---
ns: PED
confidence: verified-descriptive
---
## VI_SET_PED_VITAL

```c
// 0xC3357AF4A6E5DEC9
void VI_SET_PED_VITAL(Entity p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD79E0",
 "calls": 79,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_AMOUNT_OF_METER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float,index): FUN_144be2490 on the per-index record FUN_142b84b60(id,index) (indices 0..5) clamps against the record and calls FUN_142b84ba0; scripts refill every index with the value 0x9B2B returns (it reads +4 of the same record); bracket (SET_PED_ALERTNESS, SET_PED_ARMOUR)",
 "scripthook_vi_guess": "VI_SET_PED_VITAL",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
