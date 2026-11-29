---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_ELEVATOR_STATE

```c
// 0x69E55D6C3357A17E
unsigned int _GET_ELEVATOR_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C196A0",
 "calls": 188,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "elevator name hash -> instance -> enum +8 mapped through 9 hashes at 1463409bc (142bf1190), default 0x8451F94F; joaat resolves start, closed, opening, open, closing, moving, warping and invalid (two left); scripts test == 0x9101ACC4/0x265403D3(warping)/0xDF719C6C(moving)"
}
```
