---
ns: PED
aliases: ["_CREATE_PED_BASIC"]
confidence: rage.tools exe-ghidra-consensus
---
## _CREATE_PED_OUTFIT

```c
// 0xC3A8018F37C83A00
Any _CREATE_PED_OUTFIT(Any model, Vector3 coords, float heading, BOOL p3, BOOL p4, BOOL p5, Vector3 rotation, BOOL p7, Any outfit, Any cancelToken, int typeHandle);
```

## Parameters
* **model**:
* **coords**:
* **heading**:
* **p3**:
* **p4**:
* **p5**:
* **rotation**:
* **p7**:
* **outfit**:
* **cancelToken**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04BC8DC0",
 "calls": 3,
 "arg_cells": 13,
 "return_cells": 1,
 "evidence": "(model, pos, heading, b x3, rot, b, ptr, token, type) -> Task<Handle>: ped create core FUN_14115b2f0 with 4th arg 1; native.cs wrappers call it after awaiting _REQUEST_OUTFIT_FROM_MODEL | blind second reading: _CREATE_PED_WITH_OUTFIT_FOR_ENTITY"
}
```
