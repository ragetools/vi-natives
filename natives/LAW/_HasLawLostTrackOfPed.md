---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _HAS_LAW_LOST_TRACK_OF_PED

```c
// 0x67F550CEA2069617
BOOL _HAS_LAW_LOST_TRACK_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88EC0",
 "calls": 35,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> bool: law component 14053c150, count +0x5f2c > 0, default jurisdiction +0xcc00 -> incident 1452fb8a0 (pool DAT_14a02ceb8); true when the incident exists and 1451ad1b0 is false (1451ad1b0 = suspect seen within 1250 ms, or near the last known position +0x3020, or another sighting check); scripts pair ==0 with GET_PLAYER_WANTED_LEVEL > 1"
}
```
