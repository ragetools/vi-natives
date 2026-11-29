---
ns: EVENT
confidence: rage.tools exe-behaviour
---
## _DISABLE_SHOCKING_EVENTS

```c
// 0x9E6374B199417259
void _DISABLE_SHOCKING_EVENTS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C07420",
 "calls": 47,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool) -> 145efbd40 sets byte 1492c7408; 140dbe080 returns !(1492c7408|1492c7409) and 1492c7409 is set by SUPPRESS_SHOCKING_EVENTS_NEXT_FRAME (143c22480), so this is the persistent switch. 1 at setup, 0 at cleanup; DISABLE_REGION_VFX < it < DISABLE_VEHICLE_DISTANTLIGHTS"
}
```
