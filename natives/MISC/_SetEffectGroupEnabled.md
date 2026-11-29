---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_EFFECT_GROUP_ENABLED

```c
// 0x2F6158CF3B9BB53C
int _SET_EFFECT_GROUP_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD7050",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_SET_EFFECT_GROUP_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 1: 1436e4020(DAT_1492e0490, b) writes the enabled byte +8 of every child (+0x20 list, +0x48, +0x60); scripts toggle it 0/1 around scenes; the system behind DAT_1492e0490 is not identified"
}
```
