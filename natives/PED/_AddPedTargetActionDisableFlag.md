---
ns: PED
aliases: ["_ADD_PED_TRAIT"]
confidence: rage.tools estimate low
---
## _ADD_PED_TARGET_ACTION_DISABLE_FLAG

```c
// 0x3CA1D725E547A8A6
void _ADD_PED_TARGET_ACTION_DISABLE_FLAG(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC65B0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ADD_PED_TARGET_ACTION_DISABLE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "ped component 144ef6280 -> appends the hash to a growable unique set (+0x148, count +0x150, capacity +0x152); one call passes 0xA5F07D2E before _EVENT_SET_PED_BLOCKED_RESPONSES; noun is a guess"
}
```
