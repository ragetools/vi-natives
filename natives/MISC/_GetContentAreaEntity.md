---
ns: MISC
aliases: ["_GET_CONTENT_AREA_POSITION"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_CONTENT_AREA_ENTITY

```c
// 0x8CC0BAF364B79654
Entity _GET_CONTENT_AREA_ENTITY(int areaId);
```

## Parameters
* **areaId**:

## Return value

## Research
```json
{
 "rva": "0x03CD1130",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "143cd1130 -> 14208dca0: looks the id up in hash map 0x14ab5d228/230, finds extension of type 0x37 (144f93d60) and returns its 16 bytes at +0x50 (2 cells, typed Entity); zero when absent. One shared.cs call; noun a guess. | third blind reading agrees: _GET_CONTENT_ENTITY"
}
```
