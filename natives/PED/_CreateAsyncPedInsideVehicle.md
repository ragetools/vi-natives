---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_ASYNC_PED_INSIDE_VEHICLE

```c
// 0xC66E5C39D8F38065
Any _CREATE_ASYNC_PED_INSIDE_VEHICLE(Vehicle p0, int p1, int p2, BOOL p3, BOOL p4, BOOL p5, Any p6, int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Return value

## Research
```json
{
 "rva": "0x04BF31A0",
 "calls": 1,
 "arg_cells": 9,
 "return_cells": 1,
 "evidence": "(vehicle, model hash, seat, bool x3, i64, int) -> Task: FUN_144c0c590 looks up the model info (FUN_1401a3430), checks it is loaded and the seat via the seats component FUN_144eb3780, creates the entity and seats it; native.cs treats the result as System.Threading.Tasks.Task; bracket CREATE_ANIM_SCENE < x < CREATE_NEW_SCRIPTED_CONVERSATION rules out CREATE_PED_INSIDE_VEHICLE"
}
```
