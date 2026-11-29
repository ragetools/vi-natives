---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GRANT_INTERACTION

```c
// 0x1E2183CFA8476A5B
void _GRANT_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502530",
 "calls": 843,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_GRANT_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle): clears bit 1 of +0x8C; counterpart of 0xE269; scripts call it once _GET_HAS_INTERACTION_BEEN_COMPLETED of the previous step holds; verb invented"
}
```
