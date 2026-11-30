---
ns: HUD
confidence: rage.tools estimate low
---
## _SHOW_WARNING_MESSAGE_WITH_OPTIONS

```c
// 0x8D57FCA15522B1C4
Any _SHOW_WARNING_MESSAGE_WITH_OPTIONS(int p0, int p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044CE2F0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "HUD::_SHOW_WARNING_MESSAGE_WITH_OPTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "packs up to five (hash,bool) option pairs into a struct with a mask, validates the style hash against six values (default -0x61d76b0f), queues it on UI manager DAT_149e24df8 and returns a 64-bit key"
}
```
