---
ns: OBJECT
aliases: ["_ADD_PICKUP_DATA_TO_OBJECT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _APPLY_PICKUP_DATA_TO_OBJECT

```c
// 0x6A3EE91456A88ADE
void _APPLY_PICKUP_DATA_TO_OBJECT(Entity p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14);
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

## Research
```json
{
 "rva": "0x04C124B0",
 "calls": 2,
 "arg_cells": 16,
 "return_cells": 0,
 "evidence": "Only when the object has a pickup (144f40610, CREATE_PICKUP helper) applies the 14-cell data: flags +0x44, regen +0x20, ammo +0x50, +0x58, bytes +0x5c/+0x5d/+0x61; callers pass _TAG_GET_WEAPON_PICKUP and f_50=GET_PED_AMMO_TYPE_FROM_WEAPON. | adjudicated (A)"
}
```
