---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_WEATHER_ICON

```c
// 0xF412902D02181CB9
int _GET_WEATHER_ICON(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88760",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_WEATHER_ICON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weatherTypeHash) -> int: same weather UI record, field +0x20 (dword), stored into a UI binding field f_40; meaning guessed"
}
```
