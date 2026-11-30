---
ns: VEHICLE
aliases: ["GET_NUMBER_OF_VEHICLE_COLOURS"]
confidence: rage.tools exe-behaviour+list
---
## GET_NUM_BREAKABLE_VEHICLE_LOCK_OBJECTS

```c
// 0xED2A9000E44053EB
int GET_NUM_BREAKABLE_VEHICLE_LOCK_OBJECTS(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84D60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "144aaebd0: vehicle 140d35050 -> 145082fa0(veh+0x9c): attachment 144e4f2e0, when +0x121 bit 4 and +0xb0 set returns +0xb0 ->+0xD00; GET_BREAKABLE_VEHICLE_LOCK_OBJECT (0x46BF, 144ab3f20 -> 1401c0190) bounds its index by that same +0xD00 field; the one script loops i < this count calling GET_BREAKABLE_VEHICLE_LOCK_OBJECT(v,i) after _IS_BREAKABLE_VEHICLE_LOCK_ATTACHED; RDR2 pair; sole candidate, sorts",
 "scripthook_vi_guess": "GET_NUMBER_OF_VEHICLE_COLOURS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
