---
ns: SCRIPT
aliases: ["_TAG_HAS_SCOPE_LOADED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_IS_READY

```c
// 0x13EDF6655820CE6F
BOOL _TAG_IS_READY(int handle);
```

## Parameters
* **handle**:

## Return value

## Research
```json
{
 "rva": "0x04467EC0",
 "calls": 44,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Bool check on an int handle; scripts test it before calling GET_OR_ADD_VEHICLE/GET_OR_ADD_VOLUME and bail out when false. | third blind reading agrees: _TAG_IS_READY"
}
```
