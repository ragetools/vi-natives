---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_ALL_PED_GLOBAL_FLAGS

```c
// 0x0CB02CC860BE597F
void _CLEAR_ALL_PED_GLOBAL_FLAGS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7930",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_ALL_PED_GLOBAL_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: ped -> component FUN_144eda820 (ECS type 6), FUN_140c03aa0 zeroes the qword at +0x2f8: the two 32-bit flag masks that 0x1E9DC3DD4AF70C88 (ped, flag, value, mask-select) writes via FUN_142964ca0 and 0xA037B6BDB9712179 tests; called after SET_PED_CONFIG_FLAG(...,0) resets; sibling 0x25AB50A437E9F166 zeroes +0x2f0; noun GLOBAL is a guess"
}
```
