---
ns: PED
aliases: ["_SET_MISSION_COMPANION_PED"]
confidence: rage.tools estimate low
---
## _SET_MESH_WETNESS_LOCKED

```c
// 0x1DE2344762D1AE35
void _SET_MESH_WETNESS_LOCKED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90C10",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_MESH_WETNESS_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "143e96040 resolves the ped and writes the bool to byte +0x3b9 of component slot 7 (140fe83b0); only ufoseeker calls it, on its companion ped for modes 1-3; meaning unread"
}
```
