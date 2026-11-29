---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_DOOR_OPEN_RATIO

```c
// 0x568293CB26F4DBBC
float _GET_DOOR_OPEN_RATIO(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1BB0",
 "calls": 227,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "door-map lookup FUN_140686700(doorId) then returns half-float at +0xE4 (0 if no door); IS_DOOR_CLOSED reads the sibling half +0xEA (<0.005) and every open-ratio setter clamps to [-1,1] and writes +0xEE/+0xF0/+0xEA; scripts compare the result to -0.8, 0.2, abs<=0.1; next handler 0x3CD1C10 reads +0xEE (target ratio), consistent with GET_DOOR_OPEN_RATIO < GET_DOOR_TARGET_*; which of the two ratios +0"
}
```
