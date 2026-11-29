---
ns: UNKNOWN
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
 "estimate": "UNKNOWN::_CONNECT_ID_PAIR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, int): 144abb4f0 finds or adds a slot in a 0x290-stride table (144abad60), stores the first int and grows a list (145822ad0) with the others; gamemodes calls it after 0x161F/0x62DA in one routine; between 0x4EE5 and CONTROL_LANDING_GEAR"
}
```
