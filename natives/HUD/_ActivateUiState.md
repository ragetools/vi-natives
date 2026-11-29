---
ns: HUD
confidence: rage.tools estimate low
---
## _ACTIVATE_UI_STATE

```c
// 0x21A883569B05C95E
void _ACTIVATE_UI_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BBD00",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_ACTIVATE_UI_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1444f9720: manager DAT_149e24df0 (beside the data-binding registry) queues command type 0x5D615E8F (mode 1) with the hash; twin of B344 (mode 0, 0xD802307A); the real bracket is start-of-run..BLIP_ADD_FOR_COORDS (the DATABINDING_* listing guesses there break order)"
}
```
