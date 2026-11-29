---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_MAKE_NAME_HASH

```c
// 0xB64AF11F02C23FA3
unsigned int _GET_VEHICLE_MAKE_NAME_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86900",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle -> 14038aea0 returns a text hash; every caller boxes it as HashString into formatted text, once as {blip} {this} {0x987C name}, i.e. make before model name; MAKE < MOD keeps it before 0xAC7E"
}
```
