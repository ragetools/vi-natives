---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_MODIFIER_KEYS_OF_WEAPON

```c
// 0x63D7BB8E3FF9C42E
BOOL _GET_MODIFIER_KEYS_OF_WEAPON(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A84920",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_MODIFIER_KEYS_OF_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weapon key, &System.Guid, &int[]) -> bool: weapon table DAT_14a922bd8, guid instance (1410ff7b0, 140c59a70), 142ee4170 fills the array; noun guessed"
}
```
