---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_MAKE_NAME_HASH_FROM_MODEL

```c
// 0xC25D404CF77FA2CD
unsigned int _GET_VEHICLE_MAKE_NAME_HASH_FROM_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A868A0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(64-bit model key) -> hash: 144aab990 model table DAT_14a922f30 (key +0x20), info +0xb4 resolved by 140019da0; scripts feed it to 0x2383CE86E9D52467 (text from hash) for the make label, as they do _GET_VEHICLE_MAKE_NAME_HASH (0xB64A, the vehicle form, next handler); X_FROM_MODEL sorts before X"
}
```
