---
ns: MOBILE
aliases: ["_CHANGE_MOBILE_PHONE_STATE_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CREATE_MOBILE_PHONE_FOR_PED_WITH_PARAMS

```c
// 0x540105F37D54FE21
void _CREATE_MOBILE_PHONE_FOR_PED_WITH_PARAMS(Ped p0, Any* params);
```

## Parameters
* **p0**:
* **params**:

## Research
```json
{
 "rva": "0x04C128E0",
 "calls": 75,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, struct*{state, float 2000.0, byte, entity +0x1c, byte +0x2c, int +0x30}) runs the same core as _CREATE_MOBILE_PHONE_FOR_PED (144c221a0): checks 1418d5a50(ped,state), sets the phone component state, starts the item interaction; 75 calls. | third blind reading agrees: _CREATE_MOBILE_PHONE_FOR_PED_WITH_PARAMS"
}
```
