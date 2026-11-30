---
ns: PED
confidence: rage.tools estimate low
---
## _SET_FRIEND_PED_MODE_FLAG

```c
// 0xA222228308F4B874
void _SET_FRIEND_PED_MODE_FLAG(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90680",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_FRIEND_PED_MODE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "143e963a0 resolves the ped and writes the bool to byte +0x3ba of ped component slot 7 (140fe83b0), beside +0x3b9 that 0x1DE2 writes; ufoseeker sets it on its companion ped for modes 2/3; meaning unread"
}
```
