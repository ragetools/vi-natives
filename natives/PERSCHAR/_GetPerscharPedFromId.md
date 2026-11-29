---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _GET_PERSCHAR_PED_FROM_ID

```c
// 0xBD9503EBA72EEA97
Entity _GET_PERSCHAR_PED_FROM_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86C90",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "PERSCHAR::_GET_PERSCHAR_PED_FROM_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: int -> 14266d670 record +0xb8 -> 14512af20 entity handle (2 cells); scripts use it with itemsets and _GET_PERSCHAR_PED_INDEX"
}
```
