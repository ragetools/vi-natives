---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_MAP_DISCOVERED_CHARACTERS_OF_COMPOUND

```c
// 0xBC2126ECAD47C890
void _SET_MAP_DISCOVERED_CHARACTERS_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15830",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_MAP_DISCOVERED_CHARACTERS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, byte): thunk_FUN_142afb570 -> compound record (142af9690) byte +0x78; scripts OR a character bit into the value read by 0x58257ED08C62A66A (wave 3 _GET_LOCAL_TERRITORY_FLAG) and write it back, or clear it to 0: a per-character mask; must sort LOCKON..MATERIAL"
}
```
