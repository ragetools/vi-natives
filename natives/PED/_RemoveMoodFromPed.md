---
ns: PED
aliases: ["_REMOVE_MODIFIER_FROM_PED"]
confidence: rage.tools estimate low
---
## _REMOVE_MOOD_FROM_PED

```c
// 0x8D7996B61B2A921B
void _REMOVE_MOOD_FROM_PED(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3FC0",
 "calls": 308,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_MOOD_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "1436001a0 clears it from a second comp, 1436001f0 removes the hash from stack +0x1638 of comp 144fa1860 and unapplies the record (143600060); undoes 0x5002 with the same hash 0xE0D2835F"
}
```
