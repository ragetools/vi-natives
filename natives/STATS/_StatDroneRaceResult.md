---
ns: STATS
confidence: rage.tools exe-ghidra-consensus
---
## _STAT_DRONE_RACE_RESULT

```c
// 0x5EE48C3A7C3DDCE6
void _STAT_DRONE_RACE_RESULT(int race, Hash medal, int time, BOOL completed);
```

## Parameters
* **race**:
* **medal**:
* **time**:
* **completed**:

## Research
```json
{
 "rva": "0x04463630",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Posts stats message 0xd5 (three ints + bool == 1) via 143330bc0; only caller dronerace passes a race id, a hash from a 1..3 placement switch and a time | blind second reading: _STAT_DRONE_RACE_LAP"
}
```
