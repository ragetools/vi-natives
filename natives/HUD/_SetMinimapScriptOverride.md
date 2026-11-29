---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MINIMAP_SCRIPT_OVERRIDE

```c
// 0xC153EA3E71DE8BD8
void _SET_MINIMAP_SCRIPT_OVERRIDE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2870",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MINIMAP_SCRIPT_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> FUN_1458fb030: broadcasts message type 4 with the bool to the listener list DAT_149e24ba0 (FUN_1458fb060, the same bus 0x7639 and 0xB8FF use); shared.cs toggles it 1/0 with a stored flag; meaning a guess (bracket not ordered)"
}
```
