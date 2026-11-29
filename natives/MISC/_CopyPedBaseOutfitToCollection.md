---
ns: MISC
confidence: rage.tools estimate low
---
## _COPY_PED_BASE_OUTFIT_TO_COLLECTION

```c
// 0x01905CE10F8F2159
BOOL _COPY_PED_BASE_OUTFIT_TO_COLLECTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E836B0",
 "calls": 39,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_COPY_PED_BASE_OUTFIT_TO_COLLECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped (CPed) + collection id; checks collection (141aab2b0) then 141ad8e10(ped, coll, mode 1): walks appearance component 7 layers (+0x160/+0x168) and worn items (+0x2c4/+0x2c8) into the collection; mode 1 keeps only layers whose flag byte (table DAT_14ab567f8 keyed by layer +0x54) is clear and not tagged 0x16962B54; sibling of 0xC4A66B60 (mode 0) and 0xB50C (mode 2); 'base' is a gue"
}
```
