---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_WEATHER_FORECAST

```c
// 0x1DB7C07A600EA75A
void _GET_WEATHER_FORECAST(float p0, Any* p1, Any* p2, Vector3* p3, Entity p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03E88AA0",
 "calls": 3,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "(hoursAhead, &weather1, &weather2, &percent, &temperature?, &value, bool) void: 143eaef80 142370e40(hours) gives two cycle entries + blend, writes their weather hashes (table DAT_14ab45eb8 +0) and blend, then 144344230(0x470,...) two floats, adjusted when the bool is set and 145af8e80 false; gamemodes calls it for 24, 0 and 1..5 hours ahead with GET_CLOCK_HOURS()+i"
}
```
