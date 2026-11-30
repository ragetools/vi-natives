---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_SCRIPT_WEATHER_TRANSITION

```c
// 0xD887F29B1E4B71CB
void _RESET_SCRIPT_WEATHER_TRANSITION();
```

## Research
```json
{
 "rva": "0x03E8F9B0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "writes a zero qword over 0x14ab46140 (weather index int + float filled when a weather type is set); every call site follows CLEAR_OVERRIDE_WEATHER / CLEAR_WEATHER_TYPE_PERSIST | blind second reading: _RESET_SCRIPT_WEATHER_STATE"
}
```
