---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CLEAR_ACTIVE_FLAG_FOR_ID

```c
// 0xCB47A028930DA6E8
void _CLEAR_ACTIVE_FLAG_FOR_ID(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7F810",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CLEAR_ACTIVE_FLAG_FOR_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id): 1432e87b0 clears byte +8 of every entry of DAT_14a4a03c8 (count 14a4a03c4) whose object +0x20 == id; gamemodes.story000 passes a stored id; before 0xBFF4"
}
```
