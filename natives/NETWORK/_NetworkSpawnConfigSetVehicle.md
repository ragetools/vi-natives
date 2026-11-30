---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_SET_VEHICLE

```c
// 0x2B84C7B230DC54A4
void _NETWORK_SPAWN_CONFIG_SET_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15BF0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(vehicle) -> FUN_140d35050 (CVehicle) stored by reference at spawn config +0x27950; 0xFCD1 transforms results by that vehicle's matrix when it is set; sorts after SET_TUNING_FLOAT"
}
```
