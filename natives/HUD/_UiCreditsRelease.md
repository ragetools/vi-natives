---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _UI_CREDITS_RELEASE

```c
// 0x65093F2D88251388
BOOL _UI_CREDITS_RELEASE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CD2A0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(creditsHash) -> bool: 1444d0e60 sends UI message type 0x66439e9f (vtable 0x146687940) on channel joaat \"Credits\"; finalecredits and the story script call it unconditionally at every credits cleanup (after 0xD37D/0xD89E)"
}
```
