---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_SET_HEADING_TOWARDS_COORDS

```c
// 0x9949A125D979426A
void _NETWORK_SPAWN_CONFIG_SET_HEADING_TOWARDS_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15960",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(Vector3) -> target +0x28160 set to a position (145338810, type 4) and +0x281a0 = -1.0; the script calls it when its vector field is non-zero"
}
```
