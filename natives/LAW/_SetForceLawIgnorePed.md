---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_FORCE_LAW_IGNORE_PED

```c
// 0x8A9EF83DB9739893
void _SET_FORCE_LAW_IGNORE_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90560",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_FORCE_LAW_IGNORE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_143e96510 writes the bool to byte +0x5de0 of the ped law component (FUN_1420a0320); scripts clear it on peds together with 0x3C5C; meaning unread; between SET_EVERYONE_IGNORE_PLAYER and 0xD41C (_SET_FORCE_SUPPRESS_CRIMES)"
}
```
