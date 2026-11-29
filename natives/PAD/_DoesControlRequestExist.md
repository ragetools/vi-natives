---
ns: PAD
confidence: rage.tools exe-behaviour-medium
---
## _DOES_CONTROL_REQUEST_EXIST

```c
// 0xCAFD8DEBD7A755B7
BOOL _DOES_CONTROL_REQUEST_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BC9720",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(handle) -> bool: FUN_1441cb0b0 under the input-action registry lock DAT_14ab77b98 validates the {slot, generation, id} handle against the layer slots DAT_14ab78818 (count DAT_14ab78814, FUN_1406ccfb0); these are the handles 0xFCF5/0x57C0 add and 0xB02B removes; scripts test it before reuse; noun chosen to sort before DOES_GROUP_EXIST"
}
```
