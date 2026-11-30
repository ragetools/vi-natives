---
ns: VOLUME
aliases: ["_RELEASE_LAUNCHED_INSTANCE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _RELEASE_LOCK_VOLUMES_FOR_INSTANCE

```c
// 0xFF3177629E5EACA0
BOOL _RELEASE_LOCK_VOLUMES_FOR_INSTANCE(int instance, int p1);
```

## Parameters
* **instance**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8CC50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Loops a find on the volume-lock table DAT_14a922f78 (also _TRY_ACQUIRE_VOLUME_LOCK's) for the key and releases each hit through 14186a110, which only _RELEASE_LOCK_VOLUME also uses. Returns whether any was found. Scripts pass instance handles (f_1C, f_8->f_8). | adjudicated (new)"
}
```
