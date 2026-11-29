---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _PLAY_POSTFX

```c
// 0x5EB9148687FC9B77
void _PLAY_POSTFX(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C0FC30",
 "calls": 57,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(postfx hash, duration ms) -> 140b2cb00(hash, 0x14, duration, 1.0, 0); hashes \"bullettime\" 0x446DD766 with 0x7FFFFFFF, 500/800 ms; stopped by _ANIMPOSTFX_STOP_STACKHASH_POSTFX; same slot 0x14 as DF7A and D404; sorts PLACE_ENTITY_ON_GROUND_PROPERLY < PLAY_POSTFX < PRELOAD_POSTFX (D404)"
}
```
