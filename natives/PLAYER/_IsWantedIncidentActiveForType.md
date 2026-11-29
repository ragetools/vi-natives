---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_WANTED_INCIDENT_ACTIVE_FOR_TYPE

```c
// 0xA2DB9D3C520E55C6
BOOL _IS_WANTED_INCIDENT_ACTIVE_FOR_TYPE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8C6C0",
 "calls": 23,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_WANTED_INCIDENT_ACTIVE_FOR_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, type 0..2, BOOL p2) -> bool: law component 14053c150 slot +0x56f0 + i*0x1e0 (i = 1 for 1, 2 for 2, else 0), incident 1452fb8a0, then 1402eb220(incident+0x2b50, type) matches a record of that type; scripts pass 0 or 1; order is broken here (IS_PLAYER_WANTED_LEVEL_GREATER follows), the name assumes an IS_WANTED_ block"
}
```
