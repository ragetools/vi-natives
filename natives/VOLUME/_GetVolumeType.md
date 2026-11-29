---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _GET_VOLUME_TYPE

```c
// 0x842F0FB46148CDC9
int _GET_VOLUME_TYPE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A878D0",
 "calls": 94,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "volume -> 140e49db0, returns one of four type hashes (0x6d766374, 0x27acc35b, 0xe63a0d71, 0x9fde1ac6) chosen by the volume class vfuncs +0x38/+0x48/+0x40/+0x50; callers copy a volume with GET_VOLUME_COORDS/ROTATION/SCALE then _CREATE_ANTI_GRIEF_VOLUME"
}
```
