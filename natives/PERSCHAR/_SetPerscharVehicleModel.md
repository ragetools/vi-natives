---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _SET_PERSCHAR_VEHICLE_MODEL

```c
// 0xB8BE88D853EF6F30
void _SET_PERSCHAR_VEHICLE_MODEL(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB050",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(perschar hash, 64-bit name hash): FUN_144bdfa10 = twin of 0xB5A5 writing record +0x20 (FUN_14285b770, recursive, refreshes +0x180->+0x40 via FUN_141a602d0); storyhubs pass \"sanchez\" 0x10D323D555AC74DB and \"manchez\" 0x502184DCCEADEC47 (motorbikes) next to perschar coords, and the 0 branch skips it; sorts after 0x6878 / _SET_PERSCHAR_SCHEDULE, before 0xF390"
}
```
