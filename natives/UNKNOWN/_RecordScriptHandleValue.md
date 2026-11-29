---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _RECORD_SCRIPT_HANDLE_VALUE

```c
// 0xB485741871C710D6
void _RECORD_SCRIPT_HANDLE_VALUE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C9D0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UNKNOWN::_RECORD_SCRIPT_HANDLE_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int handle,int): 145a901f0 resolves the handle in pool DAT_14a922ec8 (index<<8|generation, same pool 6DE2 uses) and stores the int; only 'gamemodes' calls it, values 1..14"
}
```
