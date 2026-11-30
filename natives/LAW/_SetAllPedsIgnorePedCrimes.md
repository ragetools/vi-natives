---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_ALL_PEDS_IGNORE_PED_CRIMES

```c
// 0xC1633965659D7DBA
void _SET_ALL_PEDS_IGNORE_PED_CRIMES(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8FEF0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_ALL_PEDS_IGNORE_PED_CRIMES",
 "estimate_confidence": "low",
 "estimate_evidence": "sets bit 27 of the ped's law component flags (+0x10); shared.cs toggles it per player beside 0xCC94 and SET_PED_CONFIG_FLAG 948; meaning of the bit unread"
}
```
