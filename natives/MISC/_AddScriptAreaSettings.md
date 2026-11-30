---
ns: MISC
aliases: ["_ADD_VEHICLE_DRIVING_SETTINGS_TO_VOLUME"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _ADD_SCRIPT_AREA_SETTINGS

```c
// 0x4EFAAA8B00E43911
BOOL _ADD_SCRIPT_AREA_SETTINGS(int area, Any* settings);
```

## Parameters
* **area**:
* **settings**:

## Return value

## Research
```json
{
 "rva": "0x04A7E5A0",
 "calls": 408,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Adds (ctor 100,100,100,2000, flags 0x10001) or finds the script area's type-0xC2 extension and copies the script struct into it, returning true; 410 calls pass _TAG_GET_AREA or _GET_SCRIPT_AREA_FROM_NAME_HASH and {100,100,..,2000/1000/380, flag bytes} | adjudicated (B)"
}
```
