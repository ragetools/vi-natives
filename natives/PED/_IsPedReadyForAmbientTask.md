---
ns: PED
aliases: ["_IS_PED_REACTING"]
confidence: rage.tools estimate low
---
## _IS_PED_READY_FOR_AMBIENT_TASK

```c
// 0xE635BEA1F614CD7F
BOOL _IS_PED_READY_FOR_AMBIENT_TASK(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1470",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_READY_FOR_AMBIENT_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> false when physics active, a global state is set, or flag +0xe40 bit 5; else true unless task slot type 2 or the stopped check holds; airportheist uses it with !IS_PED_IN_MELEE_COMBAT; meaning unclear"
}
```
