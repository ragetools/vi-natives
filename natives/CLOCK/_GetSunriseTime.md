---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _GET_SUNRISE_TIME

```c
// 0x60C3ABAF41CD75E1
float _GET_SUNRISE_TIME();
```

## Return value

## Research
```json
{
 "rva": "0x03C0C8B0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> float: global DAT_148617fc4 * 24.0, next to the time-of-day fraction DAT_148617fc0 of 0xA152; scripts compute daylight as hours > this + 1 and < 0xCEA3 - 1 from GET_CLOCK_HOURS/MINUTES; SUNRISE < SUNSET and the pair sits between the photo statuses and GET_TIMECYCLE_MODIFIER_INDEX"
}
```
