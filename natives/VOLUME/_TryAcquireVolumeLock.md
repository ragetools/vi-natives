---
ns: VOLUME
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRY_ACQUIRE_VOLUME_LOCK

```c
// 0xCC7409CF0061A380
BOOL _TRY_ACQUIRE_VOLUME_LOCK(Any* args);
```

## Parameters
* **args**:

## Return value

## Research
```json
{
 "rva": "0x04A96540",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Parses the volume-lock args struct (entity, radius, hash list, hash) the way the volume-with-args natives do and runs the request synchronously on DAT_14a922f78; scripts branch on success. Sorts in the TRY_ run. | third blind reading agrees: _TRY_ACQUIRE_VOLUME_WITH_ARGS"
}
```
