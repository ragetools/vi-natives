---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _RELEASE_LAUNCHED_INSTANCE

```c
// 0xFF3177629E5EACA0
BOOL _RELEASE_LAUNCHED_INSTANCE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8CC50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_RELEASE_LAUNCHED_INSTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (instance handle, bool) -> bool: 14159fda0 -> 14159fdc0 (not read); the handles are the instance records (+0x1C) of 0xC602/0xBF68 in gamemodes.story000; meaning guessed; must sort between 0x18E5 and RELEASE_LOCK_VOLUME"
}
```
