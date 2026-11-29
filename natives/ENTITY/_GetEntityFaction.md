---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_FACTION

```c
// 0x5DC1ECAACB63CB15
int _GET_ENTITY_FACTION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C09E00",
 "calls": 120,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "bracket GET_ENTITY_COORDS..GET_ENTITY_FORWARD_VECTOR; entity -> hash +0x14 of its law component (FUN_144fc04a0, shared with the GET_WITNESSES_OF_ENTITY_* estimates); scripts compare it with 0x11CA4541 / 0xB09DB2C4, and 0x11CA4541 is also D2E3's faction argument; no list name in the bracket"
}
```
