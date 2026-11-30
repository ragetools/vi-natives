---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_VOLUME_AREA_WITH_FLAGS

```c
// 0xCE775B6F898FBB90
void _CLEAR_VOLUME_AREA_WITH_FLAGS(int volume, Any flags);
```

## Parameters
* **volume**:
* **flags**:

## Research
```json
{
 "rva": "0x03E83360",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "queues a request (0x145972c40) holding the volume handle and a flags value under lock 0x147c1ccd0; scripts call it right after _CLEAR_VOLUME_AREA(volume, ...) with flags 0x18C00 or 8 | third blind reading agrees: _CLEAR_VOLUME_AREA_DEFERRED"
}
```
