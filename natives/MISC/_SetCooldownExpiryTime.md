---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_COOLDOWN_EXPIRY_TIME

```c
// 0x558F3B7015323155
void _SET_COOLDOWN_EXPIRY_TIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8EB10",
 "calls": 42,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, time) -> 142b26aa0 inserts/updates a hash-keyed map 14a922ed0 only when 144db7780 says the time is still ahead of the game clock DAT_14abbef40; every call site writes GET_GAME_TIMER()+delay after reading the pair getter 0xF26BBB12D65832CF(hash,&time); bracket SET_CARGO_COMPARTMENT_OPEN..SET_CURRENT_PED_VEHICLE_WEAPON; \"cooldown\" is the call-site pattern, not an engine string"
}
```
