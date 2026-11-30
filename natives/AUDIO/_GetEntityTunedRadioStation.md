---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _GET_ENTITY_TUNED_RADIO_STATION

```c
// 0x54A9D57ABE784094
Hash _GET_ENTITY_TUNED_RADIO_STATION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4140",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Entity radio audio object dword +0x380 (0 for emitters); scripts use it as the fallback station when _GET_ENTITY_RADIO_STATION is 0 or the radio is off; sorts after _GET_ENTITY_RADIO_STATION | blind second reading: _GET_ENTITY_RADIO_STATION_INDEX"
}
```
