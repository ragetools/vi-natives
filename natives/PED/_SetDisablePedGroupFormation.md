---
ns: PED
aliases: ["_SET_DO_PED_KEEP_GROUP_FORMATION"]
confidence: rage.tools estimate low
---
## _SET_DISABLE_PED_GROUP_FORMATION

```c
// 0xD5EB02416EA6AA82
void _SET_DISABLE_PED_GROUP_FORMATION(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6660",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_DISABLE_PED_GROUP_FORMATION",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets bit0 of +0x10 in the group-member component (slot 0x23), the sibling of 0x5191's bit1; coastguardsnifferdog calls it with 1 right after SET_PED_AS_GROUP_LEADER/MEMBER."
}
```
