---
ns: STREAMING
confidence: rage.tools estimate low
---
## _GET_EXTENDED_SWITCH_STAGE

```c
// 0x0DA33E45F301059F
int _GET_EXTENDED_SWITCH_STAGE();
```

## Return value

## Research
```json
{
 "rva": "0x0445DFC0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "STREAMING::_GET_EXTENDED_SWITCH_STAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int at 1476d4d64 = switch type-4 manager (1476d4c00) +0x164, the manager CED1 and 9BBE read; gamemodes waits for > 2 before moving the partner character's perschar; meaning of the stages unknown"
}
```
