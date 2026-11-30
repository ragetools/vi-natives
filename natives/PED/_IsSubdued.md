---
ns: PED
confidence: rage.tools estimate low
---
## _IS_SUBDUED

```c
// 0x6048892F1BEB51B4
BOOL _IS_SUBDUED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2290",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_SUBDUED",
 "estimate_confidence": "low",
 "estimate_evidence": "True when the ped has ECS component slot 0x3a (table +0x3a0). Bank heist scripts toggle _0x0309AB028BDB9FDC on it, story tests PLAYER_PED_ID; noun kept from the earlier estimate."
}
```
