---
ns: PED
aliases: ["_SET_EVENT_RESPONSE_HASH_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_FLAK_ARMOUR_TYPE

```c
// 0x2A14D691EE772826
void _SET_FLAK_ARMOUR_TYPE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6DC0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_FLAK_ARMOUR_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes the value to +0x18 of ped component 0x3E, the one SET_PED_ARMOUR uses; guard setups pass 0x03A600EC beside SET_ALLOW_LOCKON_TO_PED_IF_FRIENDLY and SET_PED_ARMOUR(-1)."
}
```
