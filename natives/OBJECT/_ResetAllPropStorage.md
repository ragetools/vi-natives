---
ns: OBJECT
confidence: rage.tools estimate low
---
## _RESET_ALL_PROP_STORAGE

```c
// 0x214E627E7B9B21F8
void _RESET_ALL_PROP_STORAGE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C16370",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_RESET_ALL_PROP_STORAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bool -> walks pool DAT_14aad4598 (entries with +0x2c1 bit 3 whose entity type is 2..4) calling 143bfbba0(entry,bool), which scans the entry's +0xc4/+0xc8 item list (+0xf8 entity) like 0x4CE7; callers set 1 or 0 around switch scenes; between REMOVE_PICKUP and SET_ACTIVATE_OBJECT_PHYSICS_AS_SOON_AS_IT_IS_UNFROZEN"
}
```
