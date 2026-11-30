---
ns: HUD
aliases: ["_0x3D12B03B73A11760"]
confidence: rage.tools estimate low
---
## _HUD_QUEUE_TEXT_ENTRY

```c
// 0x3D12B03B73A11760
void _HUD_QUEUE_TEXT_ENTRY(Any p0, BOOL p1, BOOL p2, BOOL p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044BFD00",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "HUD::_HUD_QUEUE_TEXT_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14225e620: same queued command as 0xD508 with the second string null; text from object +0x18, 3 flag bits, int; shared.cs Method_9 calls (p1,1,p2,1,-1) and counts entries"
}
```
