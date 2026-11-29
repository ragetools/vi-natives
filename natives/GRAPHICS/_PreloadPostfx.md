---
ns: GRAPHICS
aliases: ["_ANIMPOSTFX_PRELOAD_POSTFX_BY_STACKHASH"]
confidence: rage.tools exe-behaviour-medium
---
## _PRELOAD_POSTFX

```c
// 0xD4042B270C1FC6CD
void _PRELOAD_POSTFX(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0FD20",
 "calls": 35,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(postfx hash) -> 145b13c40 = 141d4bd50(hash, 0x14), same 0x14 slot as _PLAY_POSTFX and _RELEASE_POSTFX; programs match DF7A (shared, gamemodes, dronerace, hightechfishing); RDR2 ANIMPOSTFX_PRELOAD_POSTFX operation; sorts after A501, before PROCESS_ENTITY_ATTACHMENTS"
}
```
