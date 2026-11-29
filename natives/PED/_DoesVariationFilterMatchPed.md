---
ns: PED
confidence: rage.tools estimate low
---
## _DOES_VARIATION_FILTER_MATCH_PED

```c
// 0x648EE3CB2A7716DB
BOOL _DOES_VARIATION_FILTER_MATCH_PED(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC9980",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_DOES_VARIATION_FILTER_MATCH_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, filter struct) -> bool: FUN_144beccc0 builds a query from the struct (+8 type 0/1, +0xc enum 1..5 -> bit, +0x10 index into DAT_1466e54d4, hash lists +0x18/+0x20/+0x28) and tests it on the ped info comp FUN_144e59150; script loops over hashes until one matches; what the filter selects is unknown"
}
```
