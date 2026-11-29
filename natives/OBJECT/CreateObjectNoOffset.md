---
ns: OBJECT
aliases: ["VI_CREATE_OBJECT_ASYNC"]
confidence: rage.tools exe-behaviour+list-signature-differs
---
## CREATE_OBJECT_NO_OFFSET

```c
// 0xB5D931480F975EE7
Any CREATE_OBJECT_NO_OFFSET(Any p0, Vector3 p1, BOOL p2, BOOL p3, BOOL p4, BOOL p5, BOOL p6, int p7, Any p8, int p9);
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

## Return value

## Research
```json
{
 "rva": "0x04C129C0",
 "calls": 8,
 "arg_cells": 11,
 "return_cells": 1,
 "evidence": "(64-bit model, Vector3, isNetwork, scriptHost, unused cell, dynamic, bool, int, cell, call-site id) -> 144c22070 -> common creator 144c217d0 with flag 1, where CREATE_OBJECT's 144c21710 passes 0, and one bool more than 0x62D7 like GTA V NO_OFFSET's extra p7; returns a Task callers poll; X_SUFFIX < X puts it before 0x62D7; both untaken; between _CREATE_MOBILE_PHONE_FOR_PED and CREATE_PICKUP_ROTATE",
 "scripthook_vi_guess": "VI_CREATE_OBJECT_ASYNC",
 "scripthook_vi_confidence": "inferred-medium"
}
```
