---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_FACTION_HOSTILITY_CHARACTERS

```c
// 0x6FE0A6811EB17395
BOOL _GET_FACTION_HOSTILITY_CHARACTERS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0ABF0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_GET_FACTION_HOSTILITY_CHARACTERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (faction hash) -> byte +8 of a 16-byte record {+0 flag, +4 time, +8 character mask, +0xC int} in swiss table DAT_147bd1c88/90 (lookup 142ace180, beside the compound table DAT_147bd1b90); scripts OR in bit 1 jason / 2 lucia (0x072B3FF4/0xD058819F, partner via 0xD619914E) and write it back with 0xFC0CDB74 (the +8 setter 142afc4c0); keys \"kingfishers\" 0x7F850CC4 and 0x15EC0179 (also a"
}
```
