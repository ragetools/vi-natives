---
ns: PED
confidence: rage.tools estimate low
---
## _GET_RESPONSE_GROUP_OF_PED

```c
// 0x21C0E8FEBFE08354
int _GET_RESPONSE_GROUP_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE500",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_RESPONSE_GROUP_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> hash (FUN_1400f1800 of +0x128) of component FUN_144ef6110; scripts keep peds of an area whose value equals a stored hash and whose 0x8D4C state is 8; component meaning unknown"
}
```
