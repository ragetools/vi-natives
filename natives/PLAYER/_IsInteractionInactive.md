---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_INTERACTION_INACTIVE

```c
// 0x3960C73EA0A64600
BOOL _IS_INTERACTION_INACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502F40",
 "calls": 30,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_INTERACTION_INACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle) -> bool: FUN_144515b20 resolves class 0xD5CBB7E8 and returns +0x80 != 1 (false for a bad handle), sibling of 0x8BA5 (+0x78 != 1); scripts re-enable an interaction (0x1E21 + 0xD54B) when it is true inside a volume and disable it when false outside; sorts after _IS_INTERACTION_GROUP_VALID"
}
```
