---
ns: PLAYER
aliases: ["_INHIBIT_PLAYER_WEAPON_SWAP"]
confidence: rage.tools estimate low
---
## _INVOKE_PLAYER_COMMAND_BY_HASH

```c
// 0x4541F51EECC19AE1
void _INVOKE_PLAYER_COMMAND_BY_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502A20",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_INVOKE_PLAYER_COMMAND_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> void: queues command type 6 with the hash and a zero vector on manager DAT_14a9ec928 (FUN_141dc53d0); scripts pass names such as com_sfh_fltpk during tutorials. Noun and verb are guesses."
}
```
