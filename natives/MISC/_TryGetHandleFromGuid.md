---
ns: MISC
aliases: ["_TRY_GET_GUID_HANDLE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _TRY_GET_HANDLE_FROM_GUID

```c
// 0x21B255C247FD2A6A
BOOL _TRY_GET_HANDLE_FROM_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A96840",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "14213b410 keys the GUID into instance map DAT_14a922d08/d10 and writes the found object's pool handle (index<<8|generation of pool 14a922ec8); returns whether found. Scripts build literal System.Guids and test it. | adjudicated (new)"
}
```
