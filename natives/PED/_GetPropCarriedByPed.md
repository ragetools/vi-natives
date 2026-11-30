---
ns: PED
aliases: ["_GET_PROJECTILE_OWNED_BY_PED"]
confidence: rage.tools estimate low
---
## _GET_PROP_CARRIED_BY_PED

```c
// 0x45C31B9F8782A497
Entity _GET_PROP_CARRIED_BY_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A857D0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PED::_GET_PROP_CARRIED_BY_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> 142568890 scans a record pool for an entry owned by the ped and returns its object handle; scripts call it when the ped has no weapon and then read its position with 0x1D4245553D40C914; noun guessed"
}
```
