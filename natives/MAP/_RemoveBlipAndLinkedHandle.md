---
ns: MAP
aliases: ["_RELEASE_RESOURCE_HANDLES"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _REMOVE_BLIP_AND_LINKED_HANDLE

```c
// 0xC1E34A625065B4E0
void _REMOVE_BLIP_AND_LINKED_HANDLE(Blip* blip, Any* linkedHandle);
```

## Parameters
* **blip**:
* **linkedHandle**:

## Research
```json
{
 "rva": "0x044C2030",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Runs SharedBy2_RemoveBlip (REMOVE_BLIP's path) on *p0, then releases *p1 as script resource 0x50 via vfunc +0xa8; callers pass &blip,&other after DOES_BLIP_EXIST and zero both | adjudicated (B)"
}
```
