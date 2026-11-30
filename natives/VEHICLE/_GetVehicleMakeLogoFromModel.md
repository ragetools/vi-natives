---
ns: VEHICLE
aliases: ["GET_VEHICLE_GROUP_FROM_MODEL"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_VEHICLE_MAKE_LOGO_FROM_MODEL

```c
// 0x23ABD12A62A2B452
Any _GET_VEHICLE_MAKE_LOGO_FROM_MODEL(Hash model);
```

## Parameters
* **model**:

## Return value

## Research
```json
{
 "rva": "0x04A86850",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Model table DAT_14a922f30 -> make key +0xb4 -> make table DAT_14a922f38 record +0x30 resolved by the text/asset handle helper; sibling of 9226 (+0x20) and 925C (+0x28). Only a native.cs wrapper. | third blind reading agrees: _GET_VEHICLE_MAKE_DESCRIPTION_FROM_MODEL"
}
```
