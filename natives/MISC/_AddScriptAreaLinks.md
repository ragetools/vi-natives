---
ns: MISC
aliases: ["_ADD_VEHICLE_DRIVING_SETTINGS_LINKED_VOLUMES"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _ADD_SCRIPT_AREA_LINKS

```c
// 0x655B8E304F96F85F
void _ADD_SCRIPT_AREA_LINKS(int area, Any* areaIds);
```

## Parameters
* **area**:
* **areaIds**:

## Research
```json
{
 "rva": "0x04A7E550",
 "calls": 40,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "144abdd50 finds the script area and its type-0xC2 extension and appends each existing area id of the int array, without duplicates, to the extension's list +0x44/+0x48; 40 calls pass _TAG_GET_AREA ids right after 0x4EFA on the same area | adjudicated (B)"
}
```
