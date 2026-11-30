---
ns: PED
aliases: ["_GET_PED_TASK_DATA_VALUE"]
confidence: rage.tools estimate low
---
## _GET_PED_STANCE_STATE

```c
// 0x63A9D53D4780C66D
int _GET_PED_STANCE_STATE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A85300",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_STANCE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> 144313540(ped,0,0,1) finds or creates a record in manager DAT_149dc62c0 and returns its +0x10; scripts return unless it equals 3; meaning open"
}
```
