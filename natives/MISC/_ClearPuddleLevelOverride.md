---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_PUDDLE_LEVEL_OVERRIDE

```c
// 0x3A56D3FE817FF82F
void _CLEAR_PUDDLE_LEVEL_OVERRIDE();
```

## Research
```json
{
 "rva": "0x03E831B0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() writes -0.01 (unset sentinel) to weather float 0x14ab46414; scripts call it in weather resets between _SET_WEATHER_SEASON_DAY and _CLEAR_WIND_DIRECTION | blind second reading: _CLEAR_RAIN_LEVEL_OVERRIDE"
}
```
