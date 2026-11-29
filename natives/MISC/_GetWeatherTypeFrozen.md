---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_WEATHER_TYPE_FROZEN

```c
// 0x538F38AD956F1774
BOOL _GET_WEATHER_TYPE_FROZEN();
```

## Return value

## Research
```json
{
 "rva": "0x03E88980",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: 143eaf130 returns byte 0x14ab461d0, the byte _SET_WEATHER_TYPE_FROZEN's core 1423721a0 writes; scripts call _SET_WEATHER_TYPE_FROZEN(1) when it is false"
}
```
