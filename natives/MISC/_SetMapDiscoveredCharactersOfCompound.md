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
 "estimate_evidence": "compound record lookup (142afa5f0) then byte +0x78 = value; scripts read it with 0x58257ED0, OR in a character bit (or clear bit 0) and write it back; cleared with 0xBA22(c,0) on reset"
}
```
