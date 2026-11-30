---
ns: MISC
aliases: ["_FIND_ACTIVE_LOCATION_FOR_BLIP"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _FIND_BLIP_LOCATION_AND_INDEX

```c
// 0xA959FDDA343677C8
Any _FIND_BLIP_LOCATION_AND_INDEX(int blip);
```

## Parameters
* **blip**:

## Return value

## Research
```json
{
 "rva": "0x03CD0510",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Same walk of location table 0x149e25070 as _FIND_BLIP_LOCATION (flag 1): finds the location whose 0x40-byte list holds the id and returns it packed with the entry's index; scripts use the low half as location, high as index. | third blind reading agrees: _FIND_BLIP_LOCATION_AND_BLIP_INDEX"
}
```
