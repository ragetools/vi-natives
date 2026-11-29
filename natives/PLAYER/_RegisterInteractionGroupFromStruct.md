---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_INTERACTION_GROUP_FROM_STRUCT

```c
// 0xD3CF049D2B06083D
int _REGISTER_INTERACTION_GROUP_FROM_STRUCT(Any p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14, Any p15, Any p16, Any p17);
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
* **p8**:
* **p9**:
* **p10**:
* **p11**:
* **p12**:
* **p13**:
* **p14**:
* **p15**:
* **p16**:
* **p17**:

## Return value

## Research
```json
{
 "rva": "0x04504D60",
 "calls": 608,
 "arg_cells": 18,
 "return_cells": 1,
 "evidence": "(struct of 18 cells) -> id: copies 0x90 bytes and FUN_1445141e0 creates the group through the same FUN_144513e70 as 0x4C941FA2 (definition from FUN_141cf90c0, positions at +0x10/+0x20/+0x30, flags +0x40..+0x48), then fills labels from the struct; sorts before 0x4C941FA2 as its longer name"
}
```
