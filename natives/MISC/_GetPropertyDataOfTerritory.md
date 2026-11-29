---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_PROPERTY_DATA_OF_TERRITORY

```c
// 0xF775795FF626DC2A
int _GET_PROPERTY_DATA_OF_TERRITORY(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0C150",
 "calls": 35,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_PROPERTY_DATA_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, &struct) -> 142afafc0: compound record +0x28, +0x2c and +0x30|DAT_147bd1c98; always returns 1. Used with blips and _GET_SECONDS_SINCE_BASE_YEAR"
}
```
