---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_WEATHER_NAME

```c
// 0xB01E03C4CC699E96
Any _GET_WEATHER_NAME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88830",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(weatherTypeHash) -> 64-bit label: same weather UI record, field +0x8, the daytime counterpart of 0x4BDD (chosen when _IS_NIGHT_TIME() is false); also used for forecast entries of 0x1DB7"
}
```
