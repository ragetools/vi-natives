---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _SET_PERSCHAR_DIRT_ZONE_LEVEL

```c
// 0x5599F0AA2537F0C7
void _SET_PERSCHAR_DIRT_ZONE_LEVEL(int p0, unsigned int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E90EE0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(perschar hash, zone hash, float 0..1) -> void: 142771f40 clamps the float, finds the perschar record (DAT_1478aba10) zone entry and stores it at +0xc, then applies the zone from the peddirt table DAT_14ab569f8 to the ped; scripts pass 0xA40C2AD1 headzone, 0x6B1510E2, 0x186C51D3 with 0"
}
```
