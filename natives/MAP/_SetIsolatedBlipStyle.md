---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_ISOLATED_BLIP_STYLE

```c
// 0x63FDF019F2DF4564
void _SET_ISOLATED_BLIP_STYLE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3510",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_ISOLATED_BLIP_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> FUN_142391240 on DAT_149e24e00: clears +0x37c and applies FUN_1427f8140 to the one hash; the single form of 0x85DB (mode 0 of the shared.cs switch when the list holds one); noun a guess"
}
```
