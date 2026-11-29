---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_TERRITORY_FEATURE_UNLOCKED

```c
// 0x2F2C2DDB1F188FC5
BOOL _IS_TERRITORY_FEATURE_UNLOCKED(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0F080",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_TERRITORY_FEATURE_UNLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, hash) -> 142afa460 compound record, 142afa550(compound, hash) item; returns item ushort +0x10 <= compound ushort [0] (a level reached); literal compound \"compoundkingfishersbreedingcamp\"; same bracket and order as D862 < 2F2C < CD56"
}
```
