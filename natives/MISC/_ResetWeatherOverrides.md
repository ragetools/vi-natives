---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_WEATHER_OVERRIDES

```c
// 0x06E9466BDBC31217
void _RESET_WEATHER_OVERRIDES();
```

## Research
```json
{
 "rva": "0x03E8FC40",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "stub: the handler takes the script lock and does nothing; every call site is weather cleanup beside CLEAR_OVERRIDE_WEATHER, CLEAR_WEATHER_TYPE_PERSIST and _SET_WEATHER_TYPE_FROZEN(0) | blind second reading: _RESET_WEATHER_OVERRIDES"
}
```
