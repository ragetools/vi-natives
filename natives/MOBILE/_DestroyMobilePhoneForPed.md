---
ns: MOBILE
confidence: rage.tools exe-behaviour-medium
---
## _DESTROY_MOBILE_PHONE_FOR_PED

```c
// 0x90BBF18029130F9D
void _DESTROY_MOBILE_PHONE_FOR_PED(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C12E30",
 "calls": 284,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(Ped, bool, bool): FUN_144c1a2f0 sets the ped's phone component state to -1 (FUN_141c97ae0(comp,-1)) and clears or ends the phone task; DES sorts between DELETE_OBJECT and DOES_OBJECT_OF_TYPE_EXIST_AT_COORDS like GTA V DESTROY_MOBILE_PHONE, which takes no ped"
}
```
