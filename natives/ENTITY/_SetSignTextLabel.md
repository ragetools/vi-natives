---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_SIGN_TEXT_LABEL

```c
// 0xF109D710F4ED27E7
void _SET_SIGN_TEXT_LABEL(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C162D0",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SIGN_TEXT_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot, text hash) -> 143c23750: same entity text component and slot writer 141f657f0 as E6A2, string from the localized text lookup 1410fbf80(hash) (empty if missing); twin of E6A2 (DIGITS < LABEL)"
}
```
