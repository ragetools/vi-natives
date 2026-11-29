---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_WEATHER_SEASON_WITH_DAY

```c
// 0xA1AFF1EBFAAD1345
void _SET_WEATHER_SEASON_WITH_DAY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91ED0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(season hash, entry hash): 142370890 finds the season (literals 0x6A4FDBC9 Spring, 0x91F6D955 Summer, 0x3EAC282A Winter) and the entry, then 1423707d0 sets both; the script calls 0xF0906FD6 instead when the season equals 0xA8DEA124() (current season); sorts between the day setter and the season setter"
}
```
