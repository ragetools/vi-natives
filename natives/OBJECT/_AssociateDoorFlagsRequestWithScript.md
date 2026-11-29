---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _ASSOCIATE_DOOR_FLAGS_REQUEST_WITH_SCRIPT

```c
// 0xB7D41A12927A624F
void _ASSOCIATE_DOOR_FLAGS_REQUEST_WITH_SCRIPT(Any p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CCD880",
 "calls": 99,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "143ceafa0: door 1417ca600(id); bool a picks the level: a=1 bit 0x20 of door+0x24 (owner +0xd4 zeroed when off), a=0 bit 0x40 (+0xd8); 141360120 (the shipped _REQUEST_DOOR_FLAGS core) stamps the calling script into +0xd4 (level 8) / +0xd8 (level 7) only while that bit is set, and _CLEAR_DOOR_FLAGS_REQUEST clears the same owner; scripts call (door,1,0); bracket ALLOW_MOTION_BLUR_DECAY..ATTACH_CAM_TO"
}
```
