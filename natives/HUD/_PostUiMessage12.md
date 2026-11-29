---
ns: HUD
confidence: rage.tools estimate low
---
## _POST_UI_MESSAGE_12

```c
// 0xDEC439A6D9502CAB
unsigned int _POST_UI_MESSAGE_12(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1D30",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_POST_UI_MESSAGE_12",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: script-object argument with entity/vector fields; FUN_1444f2310 -> FUN_1444f2380: 0xC8-byte message (FUN_1423c08e0) posted as type 12; scripts poll status 12 next to DOES_BLIP_EXIST"
}
```
