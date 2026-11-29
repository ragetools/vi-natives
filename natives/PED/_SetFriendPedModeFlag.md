---
ns: PED
confidence: rage.tools estimate low
---
## _SET_FRIEND_PED_MODE_FLAG

```c
// 0xA222228308F4B874
void _SET_FRIEND_PED_MODE_FLAG(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (ped, bool) -> void: 143e963a0 writes the bool to byte +0x3ba of ped component 140fe83b0 (slot 7), beside the +0x3b9 byte 0x1DE2 writes; ufoseeker sets it on its companion ped (tag 0xF6569F17) only in modes 2/3 after 0x1DE2(ped, 1); meaning unread"
}
```
