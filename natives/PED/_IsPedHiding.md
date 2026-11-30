---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_HIDING

```c
// 0xD90C8057DCE6B7D1
BOOL _IS_PED_HIDING(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD0990",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_HIDING",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> move component (slot 0x2c) +0x1db8 state object whose +0x18 == 0x784D94AD; scripts skip line-of-sight and item interaction for the player when true; the state name is not resolved"
}
```
