---
ns: WEAPON
aliases: ["_0x9F27FDEB59666A81"]
confidence: rage.tools estimate low
---
## _HAS_WEAPON_TYPE_AVAILABLE

```c
// 0x9F27FDEB59666A81
BOOL _HAS_WEAPON_TYPE_AVAILABLE(int category);
```

## Parameters
* **category**:

## Return value

## Research
```json
{
 "rva": "0x04C14010",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_HAS_WEAPON_TYPE_AVAILABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Accepts ids 1..37 only, maps some to hashes and checks them via the shared tunable/feature check; sits before IS_COMMERCE_DATA_FETCH_IN_PROGRESS"
}
```
