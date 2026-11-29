---
ns: MOBILE
confidence: rage.tools exe-behaviour-medium
---
## _GET_PLAYER_MOBILE_PHONE_MODE

```c
// 0xEE08AEB317290C94
int _GET_PLAYER_MOBILE_PHONE_MODE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13B90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> 144c1f0f0: phone component (145245a70, gated by 144da28f0) +0x90 int, the field 0xFB2F (estimate _SET_MOBILE_PHONE_MODE_FOR_PED, 0..2) writes; the caller sets mode 2 through 0xFB2F when this is not 2; GET_MOBILE_PHONE_MODE_FOR_PED would break the bracket GET_PICKUP_OBJECT..GET_TIME_DIFFERENCE, hence the word order"
}
```
