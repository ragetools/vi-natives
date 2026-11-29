---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_FACTION_HOSTILITY_LEVEL

```c
// 0x29D25E8CEB64B77F
int _GET_FACTION_HOSTILITY_LEVEL(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0AB80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_FACTION_HOSTILITY_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (faction hash) -> int: thunk 142afc520 returns +0xc of the faction record (142ace180) that 22F9 zeroes and 142afc500 sets; scripts switch on it for 0x15EC0179/0x3A6B47CB; sorts before 6FE0 and 9DE5 (GET_F..); level is a guess"
}
```
