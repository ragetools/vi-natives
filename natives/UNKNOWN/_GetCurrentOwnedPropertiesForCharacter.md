---
ns: UNKNOWN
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
 "estimate": "UNKNOWN::_GET_CURRENT_OWNED_PROPERTIES_FOR_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash) -> script array of {hash, kind hash} records through service 0x3b0650ff3314bd3f with element filler 144483ac0, the same service and records as 7D0E _GET_CURRENT_OWNED_PROPERTIES; X_FOR sorts before X; scripts pass the player's character and test f_4 kinds (0xE180731F)"
}
```
