---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PROTAGONIST_MODE

```c
// 0x1042FF45EADB37E1
unsigned int _GET_PROTAGONIST_MODE();
```

## Return value

## Research
```json
{
 "rva": "0x04501860",
 "calls": 110,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PROTAGONIST_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 0/1/2 from player manager +0x194 (0 when 0, 2 when >1); the shipped GET_TIME_SINCE_LAST_DEATH just before it returns the same raw +0x194, so that anchor is doubtful and the real lower bound is GET_PLAYERS_LAST_VEHICLE; meaning of +0x194 still unknown"
}
```
