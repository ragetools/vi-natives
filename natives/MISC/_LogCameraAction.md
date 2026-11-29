---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _LOG_CAMERA_ACTION

```c
// 0xB69F133EADFB8D13
void _LOG_CAMERA_ACTION(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C14430",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "struct* (7 ints) -> 144c1e500: builds the metric of vtable 0x146203970 (14262d6a0) and posts it (140bb9650) as wave-3 0xB915 does; the metric name its vtable slot 3 decodes (xor i+0x48) is 'CAMERA_ACTION'; the run B69F, B072, BCCF, BA43, B915, B632, B3F4, B82E is in the order CAMERA_ACTION < EVENT_START < LOCATION_ACTION < MICROGAME_OVER < PLAYER_PROGRESS < UI_STATE < VIBE_OVER; the LOG_ prefix is"
}
```
