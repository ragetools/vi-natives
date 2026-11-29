---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_WEATHER_SEASON_DAY

```c
// 0xF0906FD6CFF109C4
void _SET_WEATHER_SEASON_DAY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91E80",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash): within the current season (table 0x14ab46538, current index 0x14ab46548) finds the 0x28-byte entry by hash, sets index 0x14ab4654c (145eab450), notifies 14236fc90, then 14337c590(entry+4) clamps 1..365 into the day of year 0x146b16394; the sibling is passed the season hashes Spring/Summer/Winter; the WEATHER prefix comes from the bracket"
}
```
