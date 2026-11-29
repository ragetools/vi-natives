---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LIGHT_VISIBLE

```c
// 0x9C19A5E2E977D6C3
BOOL _GET_LIGHT_VISIBLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045005D0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LIGHT_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light) -> bool: FUN_144517600 = byte +0x40 of the light record; gamemodes shows it in UI slot 43 and defaults to true when no light is selected; meaning of the flag is a guess"
}
```
