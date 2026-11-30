---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_TAGS_OF_AREA_DEFINITION

```c
// 0x85225889AB617288
int _GET_TAGS_OF_AREA_DEFINITION(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C19BA0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_TAGS_OF_AREA_DEFINITION",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1e540: looks up a definition by hash (extension 0x69, class check 0x5D7AD67A), allocates a script array of its u32 list (+0x40, count +0x3c) and returns the count; scripts iterate the array. Noun is a guess."
}
```
