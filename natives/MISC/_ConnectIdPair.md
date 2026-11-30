---
ns: MISC
confidence: rage.tools estimate low
---
## _CONNECT_ID_PAIR

```c
// 0x18F2B7D8F3B285A6
void _CONNECT_ID_PAIR(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A7FEF0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_CONNECT_ID_PAIR",
 "estimate_confidence": "low",
 "estimate_evidence": "144abb4f0 finds or adds a slot for the first int in the 0x290-stride table DAT_14a922f08 (144abad60) and appends (second, third) to its growing list; gamemodes calls it in nested foreach loops after 0x161F."
}
```
