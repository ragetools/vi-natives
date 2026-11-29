---
ns: HUD
confidence: rage.tools estimate low
---
## _UNHOOK_UI_EVENT_CALLBACK

```c
// 0x73B63EE760593425
void _UNHOOK_UI_EVENT_CALLBACK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB6A0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_UNHOOK_UI_EVENT_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (type 4 or 12) -> 1444d2670 -> 14225dc10 on UI manager DAT_149e249b0: removes the calling thread's (TLS +0x1478 -> +0x348) entry from the per-type map; pair of 0x586E9365017189CF(type, delegate) which registers it; bracket UNCUFF_PED.._UNLOCK_IS_LOOTABLE forbids UNREGISTER, word guessed"
}
```
