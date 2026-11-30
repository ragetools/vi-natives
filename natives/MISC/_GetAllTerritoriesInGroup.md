---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ALL_TERRITORIES_IN_GROUP

```c
// 0x01A9E2B2E1441547
Entity _GET_ALL_TERRITORIES_IN_GROUP(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C08B70",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_ALL_TERRITORIES_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> array view: 142ace170 hash-table record, returns ptr +0x18 with count +0x14, element size 4. Called with \"finalchapter\" and 0x15EC0179; scripts iterate elements and pass each to 0xE7175 as a territory id."
}
```
