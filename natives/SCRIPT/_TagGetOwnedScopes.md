---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_GET_OWNED_SCOPES

```c
// 0xA7C8BB82E66EA20D
Any _TAG_GET_OWNED_SCOPES();
```

## Return value

## Research
```json
{
 "rva": "0x04467370",
 "calls": 8,
 "arg_cells": 0,
 "return_cells": 2,
 "evidence": "() -> span: 142a10960 returns the current script record's array at +0x40; scripts iterate it to find the entry after a stored scope hash and switch to it. Noun a guess. | blind second reading: _TAG_GET_OWNED_SCOPES"
}
```
