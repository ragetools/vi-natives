---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHOICE_BY_NAME

```c
// 0xE6BEECFBD2FD1986
int _GET_PLAYER_CHOICE_BY_NAME(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04500EB0",
 "calls": 1186,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CHOICE_BY_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group, name hash) -> interaction handle: scans group children (+0xFC/+0x100, pool DAT_14a9b3f48) for +0x24 == hash, returns +0x248; bracket _GET_PLAYER_CHARACTER_HASH (0x4500a90)..GET_PLAYER_GROUP (0x4500fd0) forces GET_PLAYER_C[H-Z]..GET_PLAYER_GR; the noun CHOICE is a placeholder, shipped vocabulary would say INTERACTION but GET_INTERACTION_* does not fit"
}
```
