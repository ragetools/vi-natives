---
ns: GRAPHICS
aliases: ["_GET_LIGHT_VISIBLE"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_VISIBLE

```c
// 0x9C19A5E2E977D6C3
BOOL _GET_MANAGED_LIGHT_VISIBLE(int p0);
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
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "light record byte +0x40; gamemodes shows it as a toggle (UI slot 43) and defaults to true when no light is selected; meaning of the flag is a guess"
}
```
