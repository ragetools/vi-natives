---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _IS_NIGHT_TIME

```c
// 0xB7F7404E9EBEE732
BOOL _IS_NIGHT_TIME();
```

## Return value

## Research
```json
{
 "rva": "0x03C0ED80",
 "calls": 40,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: 145daac20 reads the day fraction 144d9df50 (float at 0x148617fc0; its sibling 144d9df30 multiplies it by 1440.0 = minutes of day) and returns fraction <= 0.25 or >= 0.75 (before 06:00 or after 18:00); cw GET_CLOCK_MINUTES, GET_CURR_WEATHER_STATE; sorts after IS_MAP_ENTITY_PINNED"
}
```
