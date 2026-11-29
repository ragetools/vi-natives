---
ns: PED
confidence: rage.tools exe-behaviour
---
## _CLEAR_PED_MOVE_RATE_OVERRIDE

```c
// 0xA61F8F084BE6748A
void _CLEAR_PED_MOVE_RATE_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8270",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> 144bee4a0: move blend component 144d9f7c0 byte +0x1d20 = 0; SET_PED_MOVE_RATE_OVERRIDE (144be35c0) sets that byte to 1 and the rate at +0x1d1c; sorts after _CLEAR_PED_MIN_MOVE_BLEND_RATIO; in no list"
}
```
