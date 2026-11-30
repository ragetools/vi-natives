---
ns: MISC
aliases: ["_READ_TERRITORY_EVENT_TIME"]
confidence: rage.tools estimate low
---
## _READ_COMPOUND_VALUE

```c
// 0xE96C16314B175F9B
int _READ_COMPOUND_VALUE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C10160",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_READ_COMPOUND_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "linear search of 16-byte records (count DAT_147bd1c5c, beside the compound table) for (compound,key,subKey), returns field [3] or -1; scripts test != -1 for (compound, 0xF4CF4CC6, task) and > 0 for 'count'"
}
```
