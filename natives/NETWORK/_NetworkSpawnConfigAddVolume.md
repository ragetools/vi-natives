---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_ADD_VOLUME

```c
// 0xE0ACE4E7BFA22104
void _NETWORK_SPAWN_CONFIG_ADD_VOLUME(int p0, BOOL p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04C156D0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(volume, bool, int, int) -> the same entry without weight (vtable 0x1463dbfa8) added by 143243340 to the plain list (+0x438); the script picks it when the entry has no weight; sorts after ADD_VOLUME_WITH_WEIGHT"
}
```
