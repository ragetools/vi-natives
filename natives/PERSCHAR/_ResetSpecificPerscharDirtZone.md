---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _RESET_SPECIFIC_PERSCHAR_DIRT_ZONE

```c
// 0x1BEBB141206D576B
void _RESET_SPECIFIC_PERSCHAR_DIRT_ZONE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8FA30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(perschar hash, zone hash) -> void: 1427c93d0 finds the perschar record (DAT_1478aba10) and the zone in the peddirt table DAT_14ab569f8, removes its decals (145a585d0) and resets the zone timer (1427c2f60); scripts pass 0xBA9DBD81 where the list form 0x4A36 gets {0xA40C2AD1 headzone, 0xBA9DBD81}; RESET_SPECIFIC_ sorts after _RESET_SPAWN_BLOCKING_AREAS"
}
```
