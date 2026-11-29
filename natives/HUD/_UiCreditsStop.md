---
ns: HUD
confidence: rage.tools estimate low
---
## _UI_CREDITS_STOP

```c
// 0xD89EAB9077B010AB
BOOL _UI_CREDITS_STOP(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CC2F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_UI_CREDITS_STOP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (creditsHash) -> bool: 1444d1700 builds a UI message (vtable 0x146687a30, type id 0xc452b6ee) on channel joaat \"Credits\" 0xA053BDA2 and sends it via 14583f040; only in the story credits script (0x83B0D2CF) right before 0x6509; verb guessed"
}
```
