---
ns: MISC
confidence: rage.tools estimate medium
---
## _ADD_SCRIPT_AREA_TAG

```c
// 0x8077C1877E7F2923
void _ADD_SCRIPT_AREA_TAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A810",
 "calls": 2076,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_ADD_SCRIPT_AREA_TAG",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: named by the blind readers as out of order; no bracket; 0x143c1c990: area=0x1413975d0(id), finds or creates component type 0x9c (vtable 0x146536ac0) and adds the hash to its list unless present; tag literals include 0x7748019A restrictedarea; _0x09E3FC0CC35714E5(area, tag) is the removal in the same scripts"
}
```
