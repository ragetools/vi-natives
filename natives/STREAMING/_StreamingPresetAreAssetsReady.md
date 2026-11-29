---
ns: STREAMING
confidence: rage.tools estimate low
---
## _STREAMING_PRESET_ARE_ASSETS_READY

```c
// 0xD63B41849A1396D8
BOOL _STREAMING_PRESET_ARE_ASSETS_READY();
```

## Return value

## Research
```json
{
 "rva": "0x03C175E0",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "STREAMING::_STREAMING_PRESET_ARE_ASSETS_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 14587b300: preset manager DAT_14875b5a0 has a current preset (+0x58) and its state +0x568 != 8; scripts call it after 0x50A8(0xE5D3FEB6 \"preset_onthefly_render_characters\") and before 0x07F7; prefix STREAMING chosen to sort STOP_ROUTE_IN_GPS_SLOT < x < SUPPRESS_AGITATION_EVENTS_NEXT_FRAME"
}
```
