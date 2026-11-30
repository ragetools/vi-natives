---
ns: VEHICLE
aliases: ["GET_ENTITY_ATTACHED_TO_CARGOBOB", "_GET_ENTITY_ATTACHED_TO_ANY_HOOK"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_ENTITY_ATTACHED_TO_CARGOBOB

```c
// 0x6F01E9E1DD20E629
Entity _GET_ENTITY_ATTACHED_TO_CARGOBOB(Vehicle p0);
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
 "evidence": "(vehicle) -> entity from the hook/rope gadget shared with GET_ENTITY_ATTACHED_TO_TOW_TRUCK and GET_VEHICLE_ATTACHED_TO_CARGOBOB; the official name is unused and only this 2/2 handler sits in its window before ..TOW_TRUCK; scripts compare it to a tagged vehicle",
 "scripthook_vi_guess": "GET_ENTITY_ATTACHED_TO_CARGOBOB",
 "scripthook_vi_confidence": "inferred-medium"
}
```
