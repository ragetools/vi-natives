---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_ADD_VOLUME_WITH_WEIGHT

```c
// 0xC40F157BEC0A6D03
void _NETWORK_SPAWN_CONFIG_ADD_VOLUME_WITH_WEIGHT(int p0, BOOL p1, float p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04C15660",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(volume, bool, float, int, int) -> resolve class 0x2a72c62b via 1415a98f0, build an entry (vtable 0x1466fdec8: +0x10 bool, +0x18 float, +0x12/+0x13 bytes) and add it with 143243d40 to the weighted list (+0x5c0 count); twin of 0xE0AC with the float; the script sends weighted entries here"
}
```
