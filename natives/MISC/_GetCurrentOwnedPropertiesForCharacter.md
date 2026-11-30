---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_OWNED_PROPERTIES_FOR_CHARACTER

```c
// 0xB444D69D74E254E2
Any _GET_CURRENT_OWNED_PROPERTIES_FOR_CHARACTER(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445DC50",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_OWNED_PROPERTIES_FOR_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "(character hash) -> script array of {hash, kind hash} records through service 0x3b0650ff3314bd3f, same records as 7D0E; scripts pass _GET_PLAYER_CHARACTER_HASH and test for 0"
}
```
