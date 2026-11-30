---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_TASK_OF_COMPOUND_CONFIRMED

```c
// 0x90D0F9EF97816486
BOOL _IS_TASK_OF_COMPOUND_CONFIRMED(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0F0E0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_TASK_OF_COMPOUND_CONFIRMED",
 "estimate_confidence": "low",
 "estimate_evidence": "same task entry/definition pair as 0x2F2C but compares target +0x10 <= entry ushort[1] (a second, acknowledged progress count); scripts call 0x1D7F(...,0) when false, then 0x6F04"
}
```
