---
ns: PED
aliases: ["_ENABLE_PED_COMBAT_BEHAVIOUR_FLAG"]
confidence: rage.tools estimate low
---
## _ENABLE_PED_COMBAT_STANCE

```c
// 0xD7E6EB2F7F2ABEB3
void _ENABLE_PED_COMBAT_STANCE(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF3850",
 "calls": 202,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ENABLE_PED_COMBAT_STANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets override bit 0x10 at +0x756 of ped component 0x47 and writes the bool into bit 0x10 of +0x758; set with combat attributes 28/61 before TASK_COMBAT_HATED_TARGETS, restored from the saved value."
}
```
