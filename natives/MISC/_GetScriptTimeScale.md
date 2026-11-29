---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_TIME_SCALE

```c
// 0xAC6FA54338A21472
float _GET_SCRIPT_TIME_SCALE();
```

## Return value

## Research
```json
{
 "rva": "0x03E87A10",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> float: core 143eaf9a0 returns 0x146dd88f4, the exact slot SET_TIME_SCALE's core 143e957b0 writes before combining the six time-scale slots; scripts read it and ramp SET_TIME_SCALE toward a target; sorts GET_ROOM_KEY_FROM_ENTITY < SCRIPT_TIME_SCALE < SCRIPT_TIME_WITHIN_FRAME"
}
```
