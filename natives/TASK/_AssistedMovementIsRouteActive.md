---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _ASSISTED_MOVEMENT_IS_ROUTE_ACTIVE

```c
// 0x16D2DC408C14D10D
BOOL _ASSISTED_MOVEMENT_IS_ROUTE_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x044FC9D0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: same controller; true when +0x1124 != 0 and +0x11F3 is set; scripts check it before 0x8D79; sorts ARE_VEHICLE_PROP_SETS_LOADED < GET < IS < RESET_STRENGTH"
}
```
