---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_WEATHER_SEASON

```c
// 0x297621194AA4E314
void _SET_WEATHER_SEASON(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91F20",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(season hash): 14236fb30 finds the season by hash, sets 0x14ab46548 (145eab440), clamps the entry index, notifies 14236fc00/fc90, takes the day of year from the entry; arcadegamesurvivor restores it together with weather and clock state"
}
```
