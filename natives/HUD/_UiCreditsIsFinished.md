---
ns: HUD
confidence: rage.tools estimate low
---
## _UI_CREDITS_IS_FINISHED

```c
// 0xD89EAB9077B010AB
BOOL _UI_CREDITS_IS_FINISHED(int p0);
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
 "estimate": "HUD::_UI_CREDITS_IS_FINISHED",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> bool: 1444d1700 builds a UI message (vtable 146687a30) carrying the hash and sends it through the credits channel shared only with _UI_CREDITS_START/_UI_CREDITS_RELEASE (141883db0, 14583f040); introprologue calls it right before _UI_CREDITS_RELEASE(same hash)."
}
```
