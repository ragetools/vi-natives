---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_HIDING

```c
// 0xD90C8057DCE6B7D1
BOOL _IS_PED_HIDING(Entity p0);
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
 "estimate_evidence": "confidence:low: ped -> FUN_1404b7040: move-blend component (FUN_144d9f7c0) +0x1db8 object whose +0x18 == 0x784D94AD (hash not resolved); scripts skip coords and line-of-sight logic when it is true for the player; noun from the bracket only"
}
```
