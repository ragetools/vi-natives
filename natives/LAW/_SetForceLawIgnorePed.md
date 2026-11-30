---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_FORCE_LAW_IGNORE_PED

```c
// 0x8A9EF83DB9739893
void _SET_FORCE_LAW_IGNORE_PED(Ped p0, BOOL p1);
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
 "estimate_evidence": "143e96510 writes the bool to byte +0x5de0 of the ped law component (1420a0320); scripts set it on combat peds after REGISTER_TARGET and on the player ped, clear it on the player at mission end; meaning unread"
}
```
