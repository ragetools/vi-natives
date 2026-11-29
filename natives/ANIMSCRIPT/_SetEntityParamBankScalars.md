---
ns: ANIMSCRIPT
confidence: rage.tools estimate low
---
## _SET_ENTITY_PARAM_BANK_SCALARS

```c
// 0xC42E612F78EF8E8D
void _SET_ENTITY_PARAM_BANK_SCALARS(Any* p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03182A60",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_SET_ENTITY_PARAM_BANK_SCALARS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity obj, array of 32-byte {float,float,byte index,byte flag}): 143182b00 -> component 0x12 (144e586e0), 14374b6c0 per entry -> 144dab1a0; animscript fills ~96 entries from bone-angle weights next to 25AB (same array shape); the bank's engine name is not read"
}
```
