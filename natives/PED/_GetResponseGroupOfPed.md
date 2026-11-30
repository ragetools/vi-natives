---
ns: PED
confidence: rage.tools estimate low
---
## _GET_RESPONSE_GROUP_OF_PED

```c
// 0x21C0E8FEBFE08354
int _GET_RESPONSE_GROUP_OF_PED(Ped p0);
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
 "estimate_evidence": "Resolves +0x128 of the law/relationship ped component through a registry lookup (+8 of a 0x78 record); scripts keep peds whose value equals a stored id and whose 0x8D4CF3094A393F5F state is 2/5/8/11."
}
```
