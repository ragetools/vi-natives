---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_CROCODILIAN

```c
// 0x386EFFA38B75F0DE
BOOL _GET_IS_CROCODILIAN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B250",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_CROCODILIAN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 14588a730: ped (type byte 3), animal component 144fab120 +0x1a0 species hash == 0xDBB420EB (unresolved); OR-ed with GET_IS_PREDATOR, 0xCE42 and 0x78CF as one threat test; the species word is a guess (conflicts with the low name of 0xC422 before it)"
}
```
