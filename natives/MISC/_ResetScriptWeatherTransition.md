---
ns: MISC
confidence: rage.tools estimate low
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
 "estimate": "MISC::_RESET_SCRIPT_WEATHER_TRANSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: 143e97450 writes a zero qword over 0x14ab46140 (int) / 0x14ab46144 (float), which 142370c10 fills from 142370a60(weather index) when a weather type is set and 143eb2df0 (0xA830EBBC8EF3BBB2) returns; arcadegamesurvivor calls it after CLEAR_OVERRIDE_WEATHER and CLEAR_WEATHER_TYPE_PERSIST; between RESET_PLAYER_ARREST_STATE and _RESET_SPAWN_BLOCKING_AREAS"
}
```
