---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_ICON

```c
// 0xF485F847455766CC
void _SET_MISSION_HUD_ITEM_ICON(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD9C0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_ICON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash): gated setter -> FUN_142396680 writes int +0x140, binding +0xa8; scripts pass texture-like hashes (0x77EDE674, 0xBE560C82) or 0, together with 0x42E1 and then 0xE7D9(1); meaning guessed"
}
```
