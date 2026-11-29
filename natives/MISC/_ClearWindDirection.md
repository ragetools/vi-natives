---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_WIND_DIRECTION

```c
// 0xA117AF47CF2C2E11
void _CLEAR_WIND_DIRECTION();
```

## Research
```json
{
 "rva": "0x03E834B0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "writes sentinel -0.01 (0xbc23d70a) to DAT_14ab46410, the float SET_WIND_DIRECTION (0xA0A82DD5, scripthook name) sets via 143e950e0; weather reader 140d74bf0 uses the computed value when it is <0; bracket CLEAR_WEATHER_TYPE_PERSIST..GET_CLOSEST_POINT_ON_LINE"
}
```
