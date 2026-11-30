---
ns: PLAYER
aliases: ["_GET_PROTAGONIST_MODE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_RELATIONSHIP_TIER

```c
// 0x1042FF45EADB37E1
int _GET_RELATIONSHIP_TIER();
```

## Return value

## Research
```json
{
 "rva": "0x04501860",
 "calls": 110,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "same manager +0x194 clamped to 0/1/2 (0 when 0, 2 when >1); scripts map 0/1/else to \"Low\"/\"medium\"/high strings next to jason/lucia data",
 "estimate": "PLAYER::_GET_PROTAGONIST_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 0/1/2 from player manager +0x194 (0 when 0, 2 when >1); the shipped GET_TIME_SINCE_LAST_DEATH just before it returns the same raw +0x194, so that anchor is doubtful and the real lower bound is GET_PLAYERS_LAST_VEHICLE; meaning of +0x194 still unknown"
}
```
