---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_INTERACTION_ON_USE_STARTED

```c
// 0x9CC6DDA5C7E2C82E
void _UNREGISTER_INTERACTION_ON_USE_STARTED(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A830",
 "calls": 24,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_INTERACTION_ON_USE_STARTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, delegate) -> FUN_145b058f0 -> FUN_145b05920: class 0xD5CBB7E8 object; removes the matching delegate from the 12-byte list +0x810/+0x814/+0x818, the list 0x9F9B421BBF06A4A4 (rva 0x4504f00) appends to via FUN_1436cf120; mirrored run ON_TRIGGERED(+0x860) < 9CC6(+0x810) < 85D4(+0x888) < 49C4(+0x838) < STANDALONE, as register ON_TRIGGERED < 9F9B < 738C < 5223 < STANDALONE;"
}
```
