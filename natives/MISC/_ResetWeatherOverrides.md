---
ns: MISC
confidence: rage.tools estimate low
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
 "estimate": "MISC::_RESET_WEATHER_OVERRIDES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: the handler is an empty stub; every call site is weather cleanup beside CLEAR_OVERRIDE_WEATHER, CLEAR_WEATHER_TYPE_PERSIST and _SET_WEATHER_TYPE_FROZEN(0); GTA V's RESET_WANTED_RESPONSE_NUM_PEDS_TO_SPAWN() also fits the bracket and the empty signature but not the call sites"
}
```
