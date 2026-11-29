---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _GET_PERSCHAR_LAST_HEADING

```c
// 0x48DD2B067C5F1F11
float _GET_PERSCHAR_LAST_HEADING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDE70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_GET_PERSCHAR_LAST_HEADING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle (FUN_140445600) -> FUN_142858030(+0x38, +0x40): float +0xe0 of the spawned object, else of the stored record; one call stores it right after _CREATE_PERSISTENT_CHARACTER; what the float is is a guess"
}
```
