---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_BLIP_LABEL

```c
// 0x90AC4FB7C2836E4D
void _CLEAR_ENTITY_BLIP_LABEL(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06160",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_BLIP_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> FUN_1440ce580(component 140a0aa60, 0): zeroes +0xb64, which 0xDA24B7485219A805 (143c270b0) sets to a hash such as 0x75C603D9 \"rob_bank\" or 0x0018A952 \"csc_mlm_dlvr3\"; clear and set follow the +0xb60 pair (1EF2/A91F) in both address runs; LABEL is a guess"
}
```
