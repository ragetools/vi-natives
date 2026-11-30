---
ns: STREAMING
confidence: rage.tools exe-ghidra-adjudicated
---
## _STREAMING_PRESET_RENDER_CHARACTER

```c
// 0x07F7AC553636FE1F
BOOL _STREAMING_PRESET_RENDER_CHARACTER(Hash name, Entity p1, int flags);
```

## Parameters
* **name**:
* **p1**:
* **flags**:

## Return value

## Research
```json
{
 "rva": "0x03C176F0",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "143c224b0: entity -> pool handle, then a request with the perschar name, handle and flag to preset manager 14875b5a0 (14261d330, callback 14261d780); called only once preset_onthefly_render_characters is requested and ready. | adjudicated (A)"
}
```
