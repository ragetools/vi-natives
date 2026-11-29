---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_SET_VOLUME

```c
// 0x8FDF54E53E8E7186
BOOL _TAG_SET_VOLUME(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044685C0",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "142a0f730: same core shape as 0x0570 with record type 0x691362F2 (volume) and resolves the 2nd hash through the script-area lookup 1413975d0; (name, area name) -> bool; type order modelhide < volume matches handler order"
}
```
