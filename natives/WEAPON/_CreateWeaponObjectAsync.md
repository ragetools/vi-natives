---
ns: WEAPON
aliases: ["VI_CREATE_WORLD_ITEM_ASYNC"]
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_WEAPON_OBJECT_ASYNC

```c
// 0x369B62E9F091CA37
Any _CREATE_WEAPON_OBJECT_ASYNC(Any p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14, Any p15, Any p16, Any p17, Any p18, int p19);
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
* **p18**:
* **p19**:

## Return value

## Research
```json
{
 "rva": "0x04A803B0",
 "calls": 20,
 "arg_cells": 20,
 "return_cells": 1,
 "evidence": "(18-cell struct, i64, int) -> i64: copies a 0x90-byte request (owner ped f_0, weapon preset f_14 e.g. weaponpreset_shotgun_pumpaction_standard, position f_40, rotation f_50, flags) and 144ab7250 queues it with the current thread in the pending list DAT_14a4a02a0 (0x30 stride, completion callback 144ab7510), returning its id; sorts after _CREATE_VOLUME_BY_HASH",
 "scripthook_vi_guess": "VI_CREATE_WORLD_ITEM_ASYNC",
 "scripthook_vi_confidence": "inferred-medium"
}
```
