---
ns: MISC
confidence: rage.tools estimate low
---
## _FETCH_COMPOUND_SLOT_DATA

```c
// 0x5C9CF2457D368D8B
BOOL _FETCH_COMPOUND_SLOT_DATA(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C08780",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_FETCH_COMPOUND_SLOT_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "142afaad0: compound record +0x38 (slot 0) / +0x48 (slot 1), copies {u64,byte,byte} out to data, false for other slots; read twin of 80FB"
}
```
