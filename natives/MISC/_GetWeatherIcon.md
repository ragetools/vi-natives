---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_WEATHER_ICON

```c
// 0xF412902D02181CB9
int _GET_WEATHER_ICON(Hash weatherType);
```

## Parameters
* **weatherType**:

## Return value

## Research
```json
{
 "rva": "0x03E88760",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Same weather-table UI record as 0x12BE, returns dword +0x20; gamemodes stores it in the same weather UI binding as a separate field. Icon is a guess. | blind second reading: _GET_WEATHER_ICON_INDEX"
}
```
