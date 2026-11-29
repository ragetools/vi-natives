---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_ADD_POINT

```c
// 0xF790D5CA9BC464E8
void _NETWORK_SPAWN_CONFIG_ADD_POINT(Entity p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C15560",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(Vector3, float heading, float) -> spawn config [0x14aae3818]: 143242d70 appends to a 128-entry point list at +0x27120 (count +0x27920, assert when full), heading cleaned by 144c1da90, flag 0x40000 set; must sort before ADD_PROPERTY_SCRIPTED so not ADD_SPAWN_POINT; 0xF0DF clears the same count"
}
```
