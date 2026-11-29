---
ns: VEHICLE
aliases: ["GET_ENTITY_ATTACHED_TO_CARGOBOB"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_ATTACHED_TO_ANY_HOOK

```c
// 0x6F01E9E1DD20E629
Entity _GET_ENTITY_ATTACHED_TO_ANY_HOOK(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82F40",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(vehicle) -> entity: 145e8c060 reads attachment kind 2 of component 144dc40b0 (141fbbac0) with no vehicle-type test, where GET_VEHICLE_ATTACHED_TO_CARGOBOB adds a heli-type test and GET_ENTITY_ATTACHED_TO_TOW_TRUCK (next handler) adds 1438663c0; scripts call it when IS_VEHICLE_ATTACHED_TO_TRAILER is false; noun guessed",
 "scripthook_vi_guess": "GET_ENTITY_ATTACHED_TO_CARGOBOB",
 "scripthook_vi_confidence": "inferred-medium"
}
```
