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
 "estimate_evidence": "Resolves the perschar handle (shared with _DELETE_PERSCHAR) and returns float +0xe0 of its spawned object (+0x38) or stored record (+0x40); the one script stores it after _CREATE_PERSISTENT_CHARACTER. Field meaning a guess."
}
```
