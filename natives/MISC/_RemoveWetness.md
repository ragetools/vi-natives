---
ns: MISC
aliases: ["REMOVE_SCRIPT_FIRE_POSITION"]
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_WETNESS

```c
// 0x35DECF1A3B15507B
void _REMOVE_WETNESS();
```

## Research
```json
{
 "rva": "0x03E8F330",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> void: 143e99cf0 zeroes 0x14ab46220 (wetness, decays in 140d74bf0, overridden by 0x14ab46410) and 0x14ab4622c (the slower level that follows it in 140d74d60); SET_WEATHER_TYPE's last bool (143e950f0) clears the same two; story000 calls it right before SET_WEATHER_TYPE; the bracket forces REMOVE_ after REMOVE_POP_MULTIPLIER_SPHERE (RESET_ would sort after REPORT_CRIME)",
 "scripthook_vi_guess": "REMOVE_SCRIPT_FIRE_POSITION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
