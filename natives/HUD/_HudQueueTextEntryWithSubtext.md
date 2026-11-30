---
ns: HUD
aliases: ["REQUEST_STREAMED_TEXTURE"]
confidence: rage.tools estimate low
---
## _HUD_QUEUE_TEXT_ENTRY_WITH_SUBTEXT

```c
// 0xD508CB8181F36F94
void _HUD_QUEUE_TEXT_ENTRY_WITH_SUBTEXT(Any p0, Any p1, BOOL p2, BOOL p3, BOOL p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044BFBC0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "HUD::_HUD_QUEUE_TEXT_ENTRY_WITH_SUBTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14225e7a0 allocates a 0x20 command (vtable 146197e30) holding two converted strings (objects +0x18), 3 flag bits and an int, and pushes it on a lock-free queue; two-string twin of 0x3D12; shared.cs passes (p1,p2,1,p3,1,-1)"
}
```
