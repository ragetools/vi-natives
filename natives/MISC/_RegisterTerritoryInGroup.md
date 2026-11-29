---
ns: MISC
confidence: rage.tools estimate low
---
## _REGISTER_TERRITORY_IN_GROUP

```c
// 0x8637ED34701B9A10
void _REGISTER_TERRITORY_IN_GROUP(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C10710",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_REGISTER_TERRITORY_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, compound hash): thunk 142afc200 gets or creates the group record (142afa050) and appends the hash to its 4-byte array (+0x10 capacity, +0x14 count, +0x18 data) unless present; the array is what 0x01A9 (_GET_ALL_TERRITORIES_IN_GROUP) returns; one call with an enum-checked group; TERRITORY follows the wave-3 group natives"
}
```
