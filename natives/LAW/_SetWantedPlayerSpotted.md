---
ns: LAW
aliases: ["_SET_WANTED_ACTION_LOCKED"]
confidence: rage.tools estimate low
---
## _SET_WANTED_PLAYER_SPOTTED

```c
// 0xF7A9FC33FE08B0FA
void _SET_WANTED_PLAYER_SPOTTED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91960",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_PLAYER_SPOTTED",
 "estimate_confidence": "low",
 "estimate_evidence": "On a type-1 wanted incident sets bit 5 of byte +0xb272; scripts set 1 with escape time -1 (0xF1DA) and REPORT_POLICE_SPOTTED_PLAYER, and 0 with _RESET_WANTED_ESCAPE_TIME."
}
```
