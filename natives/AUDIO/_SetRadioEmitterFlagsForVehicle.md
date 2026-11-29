---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_RADIO_EMITTER_FLAGS_FOR_VEHICLE

```c
// 0x3EFE26EE3DC28856
void _SET_RADIO_EMITTER_FLAGS_FOR_VEHICLE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF9280",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_RADIO_EMITTER_FLAGS_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, mask, bool): only vehicles whose model flags +0x40a bit4 or +0x41a bit6 are set; 1406ca280(vehicle) object, mask bits 1/2/4/8 select setters 143d61cf0/d10/d30/d50(bool); scripts pass mask 8; sorts SET_POSITION_FOR_NULL_CONV_PED < x < FD27"
}
```
