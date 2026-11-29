---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_STATE_FLAG_OF_COMPOUND

```c
// 0x36F111084DF563F4
void _SET_STATE_FLAG_OF_COMPOUND(int p0, int p1, BOOL p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C16330",
 "calls": 175,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "thunk 142afa750: key = compound name hash (literal resolves to \"compoundfinalchaptermethfacility\", compound* programs); record from sorted table DAT_147bd1b90 (142af84b0); sets/clears bit arg2 of the record's flag bitset (bit 6 also counts DAT_147bd1c9c), queues script event type 0x215 with (hash,bit,bool,arg4); getter is _0xCF5DB566FA7A2231(hash,bit); \"compound\" cannot follow SET_ inside this bra"
}
```
