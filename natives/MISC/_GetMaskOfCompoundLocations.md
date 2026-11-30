---
ns: MISC
aliases: ["_GET_LOCAL_TERRITORY_FLAG"]
confidence: rage.tools estimate low
---
## _GET_MASK_OF_COMPOUND_LOCATIONS

```c
// 0x58257ED08C62A66A
BOOL _GET_MASK_OF_COMPOUND_LOCATIONS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B860",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_MASK_OF_COMPOUND_LOCATIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "Compound record (142ace490) byte +0x78 returned as a bitmask; compound* scripts test bit j per area and clear bit 0 before writing it back with setter 0xBC2126EC. Noun guessed."
}
```
