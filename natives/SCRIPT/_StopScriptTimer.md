---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _STOP_SCRIPT_TIMER

```c
// 0x6E17E8E6D54EB2D2
void _STOP_SCRIPT_TIMER(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E92610",
 "calls": 5652,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(&id): FUN_1417bb760 finds the id in the thread's +0x428 timer list, removes and frees the entry and zeroes *id; scripts call it on the stored id before registering again with 0x7F60; between SET_WIND_SPEED and SUPPRESS_CRIME_THIS_FRAME"
}
```
