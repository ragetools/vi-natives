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
 "estimate_evidence": "confidence:low: (hash, &array) -> count: 143c1e540 looks up a definition by hash (141fc53d0, class check 0x5D7AD67A), copies its u32 list +0x40 (count +0x3c) into a new script array; sibling 0xB2F5 (143c1ed00) collects a similar list via vfunc +0x28; scripts feed it _0xD4D69ABE605E6C2A(location, 0x6E96ADC3) and pass each element to 0xD9EA; noun unknown; sits between 0xD33A and HAS_MAP_STATE_PENDIN"
}
```
