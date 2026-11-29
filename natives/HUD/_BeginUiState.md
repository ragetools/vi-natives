---
ns: HUD
confidence: rage.tools estimate low
---
## _BEGIN_UI_STATE

```c
// 0xB34477990F300C57
void _BEGIN_UI_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BBF90",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_BEGIN_UI_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1444f8f80 -> 1423ae8c0(mgr, 0, hash): queues command 0xD802307A; sits just before BLIP_ADD_FOR_COORDS; called with 21A8 and 0x5759F88045FD963B after BAD6 in UI set-up code"
}
```
