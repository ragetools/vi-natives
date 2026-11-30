---
ns: PED
aliases: ["_CLEAR_ALL_PED_GLOBAL_FLAGS"]
confidence: rage.tools estimate low
---
## _CLEAR_DEFAULT_FLAG_OVERRIDES_FOR_PED

```c
// 0x0CB02CC860BE597F
void _CLEAR_DEFAULT_FLAG_OVERRIDES_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7930",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_DEFAULT_FLAG_OVERRIDES_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped): task-side component (ECS slot 0x20, shared with CLEAR_PED_SECONDARY_TASK) qword +0x2F8 = 0, the two flag masks a (ped,flag,value) setter writes; called among SET_PED_CONFIG_FLAG resets"
}
```
