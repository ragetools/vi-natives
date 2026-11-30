---
ns: STATS
aliases: ["_STAT_ID_GET_DATE"]
confidence: rage.tools exe-ghidra-official
---
## STAT_ID_GET_DATE

```c
// 0x870F945DF6893C47
BOOL STAT_ID_GET_DATE(Any* statId, Any* outValue, int numFields);
```

## Parameters
* **statId**:
* **outValue**:
* **numFields**:

## Return value

## Research
```json
{
 "rva": "0x04463D20",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves the stat id like STAT_ID_GET_INT, then service vfunc +0x58 reads into the out pointer with a field count (1 or 4 as GTA V STAT_GET_DATE); returns bool, scripts default on false. Sits between STAT_ID_GET_BOOL and _FLOAT.",
 "estimate": "STATS::_STAT_ID_GET_DATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&statId 16-byte, &out, count) -> bool via 14447c990 (not decompiled); third arg 1 or 4 like GTA V STAT_GET_DATE numFields; bracket STAT_ID_GET_BOOL..STAT_ID_GET_FLOAT leaves STAT_ID_GET_C/D/E; out is compared ==3 and !=0, so DATE is weak",
 "scripthook_vi_guess": "STAT_ID_GET_DATE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
