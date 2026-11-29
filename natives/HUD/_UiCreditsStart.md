---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _UI_CREDITS_START

```c
// 0xCC7D7FF6B1E2AA87
BOOL _UI_CREDITS_START(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044CD350",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(creditsHash, bool) -> bool: 1444d0d80 sends UI message type 0xa1772887 (vtable 0x146687800, bool at +0x18) on channel joaat \"Credits\"; finalecredits polls it until true, then waits on 0xC05AC6E32BFBAC7F (section finished) before the end music event"
}
```
