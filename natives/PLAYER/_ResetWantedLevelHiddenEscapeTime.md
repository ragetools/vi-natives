---
ns: PLAYER
aliases: ["RESET_WANTED_LEVEL_HIDDEN_ESCAPE_TIME"]
confidence: rage.tools estimate low
---
## _RESET_WANTED_LEVEL_HIDDEN_ESCAPE_TIME

```c
// 0xDAAF288E4A0E2383
void _RESET_WANTED_LEVEL_HIDDEN_ESCAPE_TIME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505E70",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_WANTED_LEVEL_HIDDEN_ESCAPE_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "(player): writes player-info +0xC0C back to the tuning default 0x14a9ad988; candidate for the GTA V name RESET_WANTED_LEVEL_HIDDEN_ESCAPE_TIME (same shape) but the field is unconfirmed; called in billionairewheelchairescape cleanup"
}
```
