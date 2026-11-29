---
ns: MISC
confidence: rage.tools estimate low
---
## _RESET_ENTITY_TRIGGER_STATE

```c
// 0x624ADDE2767A798D
void _RESET_ENTITY_TRIGGER_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1B2C0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_RESET_ENTITY_TRIGGER_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1bb20(entity): component 144d9fa40 (+0x9c) +0x42c = DAT_14abbef44, then for each slot flagged at +0x1be calls 144e74b90(slot +0xa0, 0x10, 0xff, {flag}); called on PLAYER_PED_ID 11 times; meaning not traced"
}
```
