---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_WEATHER_NAME_AT_NIGHT

```c
// 0x4BDD7280D3CBCA51
Any _GET_WEATHER_NAME_AT_NIGHT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E887D0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(weatherTypeHash) -> 64-bit label: same weather UI record, field +0x10; gamemodes selects it when _IS_NIGHT_TIME() is true and 0xB01E otherwise, for the current GET_CURR_WEATHER_STATE weather; X_AT_NIGHT sorts before X"
}
```
