---
ns: PED
confidence: rage.tools estimate low
---
## _DOES_VARIATION_FILTER_MATCH_PED

```c
// 0x648EE3CB2A7716DB
BOOL _DOES_VARIATION_FILTER_MATCH_PED(Ped p0, Any p1);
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
 "estimate_evidence": "builds a query from a script struct (+8 gender 0/1, +0xc enum 1..5, +0x10 index, hash lists +0x18/+0x20/+0x28) and tests the ped's info against it; scripts fill gender from IS_PED_MALE and tags like 'shouter'"
}
```
